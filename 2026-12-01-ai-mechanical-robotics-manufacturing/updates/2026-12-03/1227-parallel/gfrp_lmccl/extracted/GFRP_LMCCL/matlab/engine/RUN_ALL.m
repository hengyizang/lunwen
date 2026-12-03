function resultDir=RUN_ALL(inputFile,outputRoot,opts)
%RUN_ALL Reproducible joint load/mode experiment for the frozen GFRP set.
%   RUN_ALL() uses input/GFRP_single_bolt_FROZEN_v1_2026-09-27.xlsx and a
%   timestamped results directory. MATLAB R2020a or newer is recommended.
%   RUN_ALL(inputFile,outputRoot,opts) supports opts.quick (false),
%   opts.includeToolbox (true), opts.bootstrapN (2000), opts.makeFigures
%   (true), opts.computeShap (true), opts.shapBackgroundN (64), and
%   opts.shapMaxBatchRows (20000), opts.calibrateComparators (true), and
%   opts.calibrationOptions (scalar struct). V4 calibrates the primary model
%   and, by default, nonmechanics comparators by the same training-only rule.
%
%   All reported test predictions are OUT-OF-FOLD. The original 91
%   configuration groups remain within one of the five frozen outer folds;
%   candidates are selected only from each outer training partition.
    base=fileparts(mfilename('fullpath')); addpath(fullfile(base,'package'));
    if nargin<1 || isempty(inputFile)
        inputFile=fullfile(base,'input','GFRP_single_bolt_FROZEN_v1_2026-09-27.xlsx');
    end
    if nargin<2 || isempty(outputRoot), outputRoot=fullfile(base,'results'); end
    if nargin<3 || isempty(opts), opts=struct(); end
    opts=fillOptions(opts);
    % Build and validate figure options before any cross-validation work so
    % an accidental struct-array expansion fails immediately, not at export.
    figOpts=gfrp_figure_options();
    if ~isstruct(figOpts) || ~isscalar(figOpts)
        error('GFRP:FigureOptions', ...
            'gfrp_figure_options must return one scalar structure.');
    end
    data=gfrp_load_frozen(inputFile);
    datasetSHA256=sha256File(inputFile);
    expectedSHA256='0799355e51f553b57a137e856f8f1f674bc286ceeebf2ceac53e064b1b133936';
    if opts.requireFrozen && (data.info.n~=316 || data.info.nGroups~=91 || ...
            ~strcmp(datasetSHA256,expectedSHA256))
        error('GFRP:FrozenIdentity', ...
            'Expected frozen v1 (316 records, 91 groups, SHA256 %s); received %d, %d, %s.', ...
            expectedSHA256,data.info.n,data.info.nGroups,datasetSHA256);
    end
    if numel(unique(data.fold))~=5 || any(~ismember(data.fold,1:5))
        error('GFRP:OuterFolds','Expected the five frozen grouped outer folds.');
    end
    if ~isfolder(outputRoot), mkdir(outputRoot); end
    stamp=datestr(now,'yyyymmdd_HHMMSS');
    if opts.quick, runTag='QUICK'; else, runTag='FULL'; end
    resultDir=fullfile(outputRoot,['GFRP_LMCCL_V4_' runTag '_' stamp]); mkdir(resultDir);
    for folder={'models','figures_main','figures_supplement','audit','logs'}
        mkdir(fullfile(resultDir,folder{1}));
    end
    diary(fullfile(resultDir,'logs','run_log.txt')); diary on;
    cleanup=onCleanup(@()diary('off')); %#ok<NASGU>
    fprintf('Input: %s\nRecords: %d, configurations: %d, folds: %d\n', ...
        inputFile,data.info.n,data.info.nGroups,data.info.nFolds);
    fprintf('MATLAB: %s\nStarted: %s\n',version,datestr(now,31));
    if opts.quick
        fprintf('QUICK check: 2 inner folds, one prespecified candidate/family.\n');
    end
    specs=gfrp_model_specs(opts.includeToolbox);
    specs=specs(~ismember(string({specs.name}),string(opts.disabledModels)));
    if ~any(strcmp({specs.name},'LMCCL'))
        error('GFRP:PrimaryRequired','LMCCL is the primary model and cannot be disabled.');
    end
    modelAvailability=modelAvailabilityRows(opts.includeToolbox,specs,opts.disabledModels,opts.calibrateComparators);
    if opts.computeShap && ~any(strcmp({specs.name},opts.shapModel))
        error('GFRP:SHAP:UnknownModel', ...
            'opts.shapModel=%s is not among the enabled model specifications.', ...
            opts.shapModel);
    end
    fprintf('Models enabled: %s\n',strjoin({specs.name},', '));
    oof=table(); foldMetrics=table(); classRows=table();
    tuning=table(); parameters=table(); optimizerAudit=table();
    taskSelection=table();modeSelectionCandidates=table();
    calibrationAudit=table();calibrationTraining=table();
    shapLoad=table(); shapMode=table(); shapAudit=table();
    for s=1:numel(specs)
        spec=gfrp_prepare_spec(specs(s),opts.quick);
        fprintf('Model %s (%d candidates)\n',spec.name,numel(spec.candidates));
        if any(strcmp(spec.family,{'CalibratedLMCCL','DecoupledLMCCL'}))
            fprintf('  Independent search: %d load and %d mode candidates.\n', ...
                numel(spec.candidates{1}.loadCandidates),numel(spec.candidates{1}.modeCandidates));
        end
        for k=1:5
            tr=data.fold~=k; te=data.fold==k;
            [cfg,detail]=gfrp_select_config(spec,data.X(tr,:),data.yLoad(tr), ...
                data.modeIdx(tr),data.group(tr),opts.innerFolds);
            detail.outer_fold=repmat(k,height(detail),1);
            tuning=appendRows(tuning,detail);
            tStart=tic;
            m=fitSelected(spec,data.X(tr,:),data.yLoad(tr), ...
                data.modeIdx(tr),cfg,data.group(tr),opts);
            [ca,ct]=calibrationRows(m,'outer_train',k);
            calibrationAudit=appendRows(calibrationAudit,ca);
            calibrationTraining=appendRows(calibrationTraining,ct);
            optimizerAudit=appendRows(optimizerAudit,gfrp_optimizer_audit(m,'outer_train',k));
            [ts,mc]=gfrp_v3_selection_rows(m,'outer_train',k);
            taskSelection=appendRows(taskSelection,ts);
            modeSelectionCandidates=appendRows(modeSelectionCandidates,mc);
            if isfield(m,'audit') && isfield(m.audit,'physics_solver_exitflag') && ...
                    m.audit.physics_solver_exitflag<=0
                fprintf('  NOTE: %s fold %d physics solver did not certify convergence; see Optimizer_Audit.\n',spec.name,k);
            end
            seconds=toc(tStart);
            if ~isfield(m,'params'), m.params=struct(); end
            m.params.fit_seconds=seconds;
            [p,prob,capacity]=gfrp_predict_family(m,data.X(te,:));
            [~,predMode]=max(prob,[],2);
            foldPrediction=predictionRows(data,te,spec.name,p,predMode,prob,capacity);
            oof=appendRows(oof,foldPrediction);
            if opts.saveOuterModels
                trainingRecordID=string(data.X.record_id(tr));
                testRecordID=string(data.X.record_id(te));
                save(fullfile(resultDir,'models',sprintf('Outer_%s_Fold_%d.mat',spec.name,k)), ...
                    'm','cfg','trainingRecordID','testRecordID','foldPrediction','-v7.3');
            end
            if opts.computeShap && strcmp(spec.name,opts.shapModel)
                shapOpts=struct();
                shapOpts.backgroundMaxRows=opts.shapBackgroundN;
                shapOpts.backgroundGroupID=data.group(tr);
                shapOpts.maxBatchRows=opts.shapMaxBatchRows;
                shapOpts.modelName=spec.name;
                shapOpts.foldID=k;
                shapResult=gfrp_grouped_shap(m, ...
                    data.X(tr,:),data.X(te,:),shapOpts);
                loadTolerance=max(1,max(abs(double(p(:)))))*1e-8;
                if max(abs(shapResult.predicted_load_kN-double(p(:))))>loadTolerance || ...
                        max(abs(shapResult.predicted_mode_probability(:)-double(prob(:))))>1e-9
                    error('GFRP:SHAP:OOFConsistency', ...
                        'Full-coalition SHAP prediction differs from stored OOF prediction.');
                end
                [foldShapLoad,foldShapMode,foldShapAudit]= ...
                    gfrp_shap_fold_tables(shapResult, ...
                    string(data.X.record_id(te)),k);
                shapLoad=appendRows(shapLoad,foldShapLoad);
                shapMode=appendRows(shapMode,foldShapMode);
                shapAudit=appendRows(shapAudit,foldShapAudit);
            end
            [metric,perClass]=gfrp_metrics(data.yLoad(te),p,data.modeIdx(te),prob,spec.name,k);
            foldMetrics=appendRows(foldMetrics,metric);
            classRows=appendRows(classRows,perClass);
            parameters=appendRows(parameters,gfrp_parameter_rows(m,'outer_train',k));
            fprintf('  Fold %d | n=%d | MAE=%.4f kN | macro-F1=%.4f | %.1f sec\n', ...
                k,sum(te),metric.MAE,metric.MacroF1,seconds);
        end
    end
    for s=1:numel(specs)
        name=string(specs(s).name);
        take=string(oof.model)==name;
        if sum(take)~=data.info.n || ...
                numel(unique(string(oof.record_id(take))))~=data.info.n
            error('GFRP:OOFIntegrity','Model %s lacks exactly one OOF prediction per record.',name);
        end
    end
    shapGlobalLoad=table(); shapGlobalMode=table();
    shapGlobalModeOverall=table();
    if opts.computeShap
        if height(shapLoad)~=data.info.n || height(shapMode)~=7*data.info.n || ...
                height(shapAudit)~=5 || ...
                numel(unique(string(shapLoad.record_id)))~=data.info.n
            error('GFRP:SHAP:OOFIntegrity', ...
                'SHAP export must contain one load row and seven mode rows per OOF record.');
        end
        [shapGlobalLoad,shapGlobalMode,shapGlobalModeOverall]= ...
            gfrp_shap_summarize(shapLoad,shapMode);
    end
    pooled=table(); pooledClass=table();
    for s=1:numel(specs)
        take=string(oof.model)==string(specs(s).name);
        T=oof(take,:);
        P=probabilityColumns(T);
        [r,c]=gfrp_metrics(double(T.y_true),double(T.y_pred), ...
            double(T.mode_true),P,specs(s).name,0);
        pooled=appendRows(pooled,r); pooledClass=appendRows(pooledClass,c);
    end
    pooled.Score=gfrp_selection_score(pooled,data.yLoad);
    [~,ix]=sort(pooled.Score,'ascend');
    ranking=pooled(ix,:); ranking.Rank=(1:height(ranking))';
    ranking=movevars(ranking,'Rank','Before','model');
    fprintf('Primary prespecified: LMCCL. Lowest descriptive CV score: %s\n',ranking.model(1));
    comparators=setdiff({specs.name},{'LMCCL'},'stable');
    bootstrap=gfrp_group_bootstrap(oof,comparators,opts.bootstrapN,20260927);

    % Full-data refits are deployment artifacts and never overwrite OOF scores.
    finalModels=struct(); fullTuning=table();
    for s=1:numel(specs)
        spec=gfrp_prepare_spec(specs(s),opts.quick);
        [cfg,detail]=gfrp_select_config(spec,data.X,data.yLoad, ...
            data.modeIdx,data.group,opts.innerFolds);
        detail.outer_fold=repmat(0,height(detail),1);
        fullTuning=appendRows(fullTuning,detail);
        model=fitSelected(spec,data.X,data.yLoad,data.modeIdx,cfg,data.group,opts);
        [ca,ct]=calibrationRows(model,'full_data',0);
        calibrationAudit=appendRows(calibrationAudit,ca);
        calibrationTraining=appendRows(calibrationTraining,ct);
        optimizerAudit=appendRows(optimizerAudit,gfrp_optimizer_audit(model,'full_data',0));
        [ts,mc]=gfrp_v3_selection_rows(model,'full_data',0);
        taskSelection=appendRows(taskSelection,ts);
        modeSelectionCandidates=appendRows(modeSelectionCandidates,mc);
        finalModels.(spec.name)=model;
        parameters=appendRows(parameters,gfrp_parameter_rows(model,'full_data',0));
    end
    tuning=appendRows(tuning,fullTuning);
    save(fullfile(resultDir,'models','Final_Models.mat'),'finalModels', ...
        'specs','modelAvailability','opts','datasetSHA256','-v7.3');

    mainWorkbook=fullfile(resultDir,'Publication_Tables.xlsx');
    readme=table( ...
        ["Run protocol";"Dataset records";"Independent configurations";"Outer grouped folds"; ...
         "Primary proposed model";"Models evaluated";"Mode classes";"Dataset SHA256"; ...
         "Accuracy source";"Model selection caveat";"Test-set intervals"; ...
         "SHAP analysis";"Execution environment";"V4 calibration"; ...
         "Calibration comparison";"Calibration diagnostics"], ...
        [string(runTag);string(data.info.n);string(data.info.nGroups);"5";"LMCCL"; ...
         string(strjoin({specs.name},', '));"Mode 1 to Mode 7"; ...
         string(datasetSHA256);"Prespecified five-fold OOF predictions"; ...
         "Ranking is descriptive; QUICK results are not for publication"; ...
         "Unavailable for RUN_ALL point models; use separate RUN_CALIBRATION_AUDIT proper-trained models"; ...
         shapReadmeValue(opts); ...
         string(version); ...
         "Group-OOF temperature and bounded load-bias calibration with training-only acceptance gates"; ...
         calibrationComparisonText(opts); ...
         "Internal calibration diagnostics are not independent test results or coverage guarantees"], ...
         'VariableNames',{'Item','Value'});
    writetable(readme,mainWorkbook,'Sheet','Readme','UseExcel',false);
    writetable(ranking,mainWorkbook,'Sheet','Model_Ranking','UseExcel',false);
    writetable(modelAvailability,mainWorkbook, ...
        'Sheet','Model_Availability','UseExcel',false);
    writetable(pooled,mainWorkbook,'Sheet','Load_Mode_Metrics','UseExcel',false);
    upgradeComparison=gfrp_upgrade_comparison(pooled);
    if ~isempty(upgradeComparison)
        writetable(upgradeComparison,mainWorkbook, ...
            'Sheet','Upgrade_Comparison','UseExcel',false);
    end
    writetable(foldMetrics,mainWorkbook,'Sheet','CV_Fold_Metrics','UseExcel',false);
    writetable(pooledClass,mainWorkbook,'Sheet','Class_Metrics','UseExcel',false);
    writetable(classRows,mainWorkbook,'Sheet','Class_by_Fold','UseExcel',false);
    if ~isempty(bootstrap)
        writetable(bootstrap,mainWorkbook,'Sheet','Grouped_Bootstrap_CI','UseExcel',false);
    end
    writetable(gfrp_subgroup_metrics(oof),mainWorkbook, ...
        'Sheet','LMCCL_Subgroups','UseExcel',false);
    writetable(parameters,mainWorkbook,'Sheet','Model_Parameters','UseExcel',false);
    writetable(optimizerAudit,mainWorkbook,'Sheet','Optimizer_Audit','UseExcel',false);
    writetable(taskSelection,mainWorkbook,'Sheet','V3_Task_Selection','UseExcel',false);
    writetable(modeSelectionCandidates,mainWorkbook,'Sheet','V3_Mode_Candidates','UseExcel',false);
    if ~isempty(calibrationAudit)
        writetable(calibrationAudit,mainWorkbook,'Sheet','V4_Calibration_Audit','UseExcel',false);
    end
    if ~isempty(calibrationTraining)
        writetable(calibrationTraining,mainWorkbook,'Sheet','V4_Calibration_Training','UseExcel',false);
    end
    writetable(tuning,mainWorkbook,'Sheet','Inner_CV_Tuning','UseExcel',false);
    qaTable=qaRows(data);
    writetable(qaTable,mainWorkbook,'Sheet','QA_Flags','UseExcel',false);
    if opts.computeShap
        writetable(shapGlobalLoad,mainWorkbook, ...
            'Sheet','SHAP_Global_Load','UseExcel',false);
        writetable(shapGlobalMode,mainWorkbook, ...
            'Sheet','SHAP_Global_Mode','UseExcel',false);
        writetable(shapGlobalModeOverall,mainWorkbook, ...
            'Sheet','SHAP_Mode_Overall','UseExcel',false);
        writetable(shapAudit,mainWorkbook, ...
            'Sheet','SHAP_Fold_Audit','UseExcel',false);

        shapWorkbook=fullfile(resultDir,'SHAP_Analysis.xlsx');
        shapReadme=shapMetadataRows(opts,shapAudit);
        writetable(shapReadme,shapWorkbook,'Sheet','README','UseExcel',false);
        writetable(shapLoad,shapWorkbook,'Sheet','Load_OOF','UseExcel',false);
        writetable(shapMode,shapWorkbook,'Sheet','Mode_OOF','UseExcel',false);
        writetable(shapGlobalLoad,shapWorkbook,'Sheet','Global_Load','UseExcel',false);
        writetable(shapGlobalMode,shapWorkbook,'Sheet','Global_Mode','UseExcel',false);
        writetable(shapGlobalModeOverall,shapWorkbook, ...
            'Sheet','Global_Mode_Overall','UseExcel',false);
        writetable(shapAudit,shapWorkbook,'Sheet','Fold_Audit','UseExcel',false);
    end

    predictionsPath=fullfile(resultDir,'Verified_Test_Predictions.xlsx');
    writetable(oof,predictionsPath,'Sheet','OOF_All_Models','UseExcel',false);
    writetable(oof(string(oof.model)=="LMCCL",:),predictionsPath, ...
        'Sheet','OOF_Proposed_LMCCL','UseExcel',false);
    writetable(foldMetrics,predictionsPath,'Sheet','Fold_Metrics','UseExcel',false);
    figureIndex=table(); shapPlotData=struct();
    if opts.makeFigures
        figureIndex=gfrp_make_figures(oof,ranking, ...
            fullfile(resultDir,'figures_main'), ...
            fullfile(resultDir,'figures_supplement'),figOpts);
        if opts.computeShap
            figOpts.modelLabel=opts.shapModel;
            figOpts.shapMethodLabel='exact grouped interventional SHAP';
            [shapFigureIndex,shapPlotData]=gfrp_make_shap_figures( ...
                shapLoad,shapGlobalLoad,shapGlobalMode, ...
                fullfile(resultDir,'figures_main'), ...
                fullfile(resultDir,'figures_supplement'),figOpts);
            figureIndex=appendRows(figureIndex,shapFigureIndex);
        end
        writetable(figureIndex,fullfile(resultDir,'Figure_Index.xlsx'), ...
            'Sheet','Figures','UseExcel',false);
        writeCaptions(figureIndex,fullfile(resultDir,'CAPTIONS_EN.md'));
    end
    figureData=fullfile(resultDir,'Figure_Plot_Data.xlsx');
    writetable(oof(string(oof.model)=="LMCCL",:),figureData, ...
        'Sheet','LMCCL_OOF','UseExcel',false);
    writetable(ranking,figureData,'Sheet','Model_Comparison','UseExcel',false);
    if opts.computeShap
        writetable(shapGlobalLoad,figureData, ...
            'Sheet','SHAP_Load_Global','UseExcel',false);
        writetable(shapGlobalMode,figureData, ...
            'Sheet','SHAP_Mode_Global','UseExcel',false);
        writetable(shapLoad,figureData, ...
            'Sheet','SHAP_Load_OOF','UseExcel',false);
        if opts.makeFigures && isfield(shapPlotData,'LoadDistribution')
            writetable(shapPlotData.LoadDistribution,figureData, ...
                'Sheet','SHAP_Load_Distribution','UseExcel',false);
        end
    end
    manifest=struct('status','MATLAB_RUN_COMPLETED','created_utc', ...
        char(datetime('now','TimeZone','UTC','Format','yyyy-MM-dd HH:mm:ss')), ...
        'dataset_file',inputFile,'dataset_sha256',datasetSHA256, ...
        'n_records',data.info.n,'n_configurations',data.info.nGroups, ...
        'n_outer_folds',5,'n_models',numel(specs), ...
        'n_oof_rows',height(oof),'n_figures',height(figureIndex), ...
        'run_protocol',runTag,'run_options',opts,'matlab_version',version, ...
        'primary_model','LMCCL','notes', ...
        'Group-held-out OOF metrics are observed estimates, not a guarantee of superiority; rare classes may be absent from train folds.');
    manifest.models_run={specs.name};
    manifest.package_version='4.0.0';
    manifest.primary_model_family='CalibratedLMCCL';
    manifest.probability_policy='Base predictions: one common 0.02 mixture with configuration-weighted Dirichlet(0.5) training prior; accepted V4 scalar temperature is applied afterwards without a second mixture';
    manifest.selection_protocol='Independent grouped inner-OOF load/mode selection; conservative inner-only mode-head gate';
    manifest.development_status='Method development informed by previous results on this database, not an untouched external test';
    manifest.physics_budget='All mechanics candidates: 12000 evaluations x 3 deterministic starts (FULL)';
    manifest.selection_score='MAE/median(load)+0.5*(1-F1_fixed7)+0.05*min(3,LogLoss/log(7))';
    manifest.inner_splitter='Balanced configuration-disjoint v2';
    manifest.v4_calibration='Training-only grouped OOF temperature and bounded global load-bias calibration; identity fallback when internal crossfit gates fail';
    manifest.calibrate_nonmechanics_comparators=opts.calibrateComparators;
    manifest.calibration_comparison=char(calibrationComparisonText(opts));
    manifest.calibration_diagnostics_note='Internal diagnostics are not an independent validation set; only outer OOF scores evaluate the final pipeline';
    manifest.prediction_intervals='RUN_ALL point predictions have no conformal intervals; RUN_CALIBRATION_AUDIT evaluates separate proper-trained predictors';
    manifest.timing_scope='Per-fold seconds include selected fitting and V4 calibration where enabled, exclude the initial outer-training configuration search, and can benefit from the mechanics cache; not standalone algorithm runtimes';
    if opts.computeShap
        shapGroups=gfrp_shap_groups();
        manifest.shap_model=opts.shapModel;
        manifest.shap_method='Exact grouped interventional Shapley; OOF fold-training background';
        manifest.shap_groups={shapGroups.label};
        manifest.shap_background_max=opts.shapBackgroundN;
        manifest.n_shap_load_rows=height(shapLoad);
        manifest.n_shap_mode_rows=height(shapMode);
        manifest.max_abs_shap_additivity_load_kN= ...
            max(double(shapAudit.MaxAbsAdditivityLoad_kN));
        manifest.max_abs_shap_additivity_mode_probability= ...
            max(double(shapAudit.MaxAbsAdditivityMode_prob));
    end
    fid=fopen(fullfile(resultDir,'audit','Export_manifest.json'),'w');
    fprintf(fid,'%s\n',jsonencode(manifest)); fclose(fid);
    fprintf('Completed: %s\n',resultDir);
end

function opts=fillOptions(opts)
    if ~isstruct(opts)||~isscalar(opts)
        error('GFRP:Options','opts must be a scalar structure.');
    end
    defaults=struct('quick',false,'includeToolbox',true, ...
        'bootstrapN',2000,'makeFigures',true,'innerFolds',3, ...
        'requireFrozen',true,'computeShap',true,'saveOuterModels',true, ...
        'shapModel','LMCCL','shapBackgroundN',64,'disabledModels',{{}}, ...
        'shapMaxBatchRows',20000,'calibrateComparators',true, ...
        'calibrationOptions',struct());
    names=fieldnames(defaults);
    for i=1:numel(names)
        if ~isfield(opts,names{i}), opts.(names{i})=defaults.(names{i}); end
    end
    if ~(ischar(opts.disabledModels)||isstring(opts.disabledModels)||iscellstr(opts.disabledModels))
        error('GFRP:DisabledModels','disabledModels must contain model names as text.');
    end
    disabled=string(opts.disabledModels);
    known=["LMCCL","LMCCL_V3","LMCCL_V2","LMCCL_Legacy","CapacityOnly","Ridge", ...
        "KernelRBF","KNN","MeanPrior","RandomForest","SVM_ECOC", ...
        "GaussianProcess_ECOC","BoostedTrees"];
    if any(ismissing(disabled(:)))||any(strlength(disabled(:))==0)|| ...
            any(~ismember(disabled(:),known))
        error('GFRP:DisabledModels','Unknown or empty model name in disabledModels.');
    end
    if any(disabled(:)=="LMCCL")
        error('GFRP:PrimaryRequired','LMCCL is the primary model and cannot be disabled.');
    end
    opts.disabledModels=cellstr(unique(disabled(:),'stable'));
    for key={'quick','includeToolbox','makeFigures','requireFrozen','computeShap','saveOuterModels','calibrateComparators'}
        v=opts.(key{1});
        if ~isscalar(v) || ~(islogical(v) || (isnumeric(v) && ismember(v,[0 1])))
            error('GFRP:Options','opts.%s requires a scalar logical value.',key{1});
        end
        opts.(key{1})=logical(v);
    end
    if ~isscalar(opts.innerFolds) || ~isfinite(opts.innerFolds) || ...
            opts.innerFolds~=round(opts.innerFolds) || opts.innerFolds<2 || opts.innerFolds>5
        error('GFRP:Options','opts.innerFolds must be an integer 2 to 5.');
    end
    if ~isscalar(opts.bootstrapN) || ~isfinite(opts.bootstrapN) || ...
            opts.bootstrapN~=round(opts.bootstrapN) || opts.bootstrapN<40
        error('GFRP:Options','opts.bootstrapN must be an integer >=40.');
    end
    if ~(ischar(opts.shapModel) || ...
            (isstring(opts.shapModel) && isscalar(opts.shapModel) && ...
            ~ismissing(opts.shapModel) && strlength(opts.shapModel)>0))
        error('GFRP:Options','opts.shapModel must be scalar text.');
    end
    opts.shapModel=char(string(opts.shapModel));
    for key={'shapBackgroundN','shapMaxBatchRows'}
        v=opts.(key{1});
        if ~isnumeric(v) || ~isreal(v) || ~isscalar(v) || isnan(v) || ...
                v<=0 || (~isinf(v) && v~=round(v))
            error('GFRP:Options', ...
                'opts.%s must be a positive integer or Inf.',key{1});
        end
        opts.(key{1})=double(v);
    end
    if opts.quick
        opts.innerFolds=2;
        opts.bootstrapN=min(opts.bootstrapN,200);
        opts.shapBackgroundN=min(opts.shapBackgroundN,8);
        opts.shapMaxBatchRows=min(opts.shapMaxBatchRows,4000);
    end
    if ~isstruct(opts.calibrationOptions)||~isscalar(opts.calibrationOptions)
        error('GFRP:Options','opts.calibrationOptions must be a scalar structure.');
    end
    for key={'folds','selectionFolds'}
        if ~isfield(opts.calibrationOptions,key{1})
            opts.calibrationOptions.(key{1})=opts.innerFolds;
        end
    end
    if ~isfield(opts.calibrationOptions,'nestedSelection')
        opts.calibrationOptions.nestedSelection=true;
    end
end

function tableA=appendRows(tableA,tableB)
    if isempty(tableB), return; end
    if isempty(tableA), tableA=tableB;
    else, tableA=[tableA;tableB]; end
end

function model=fitSelected(spec,X,y,cls,cfg,groups,opts)
% Calibration is fitted after base-configuration selection, never on test rows.
    if strcmp(spec.family,'CalibratedLMCCL')
        baseSpec=spec;baseSpec.family='DecoupledLMCCL';
        model=gfrp_fit_v4_calibrated(baseSpec,X,y,cls,cfg,groups,opts.calibrationOptions);
    elseif opts.calibrateComparators && isNonmechanics(spec.family)
        model=gfrp_fit_v4_calibrated(spec,X,y,cls,cfg,groups,opts.calibrationOptions);
    else
        model=gfrp_fit_family(spec,X,y,cls,cfg,groups);
    end
end

function tf=isNonmechanics(family)
    tf=any(strcmp(family,{'Ridge','KernelRBF','KNN','MeanPrior', ...
        'RandomForest','SVM_ECOC','GaussianProcess_ECOC','BoostedTrees'}));
end

function [audit,training]=calibrationRows(model,phase,fold)
    audit=table();training=table();
    if ~isfield(model,'calibration')||~isfield(model.calibration,'audit')
        return;
    end
    values=model.calibration.audit;
    if ~isstruct(values)||~isscalar(values)
        error('GFRP:V4:Audit','Calibration audit must be one scalar structure.');
    end
    keys=fieldnames(values);
    for j=1:numel(keys)
        value=values.(keys{j});
        if (isnumeric(value)||islogical(value))&&isscalar(value)
            continue;
        elseif (ischar(value)&&isrow(value))||(isstring(value)&&isscalar(value))
            values.(keys{j})=string(value);
        else
            values.(keys{j})=string(jsonencode(value));
        end
    end
    detail=struct2table(values,'AsArray',true);
    prefix=table(string(phase),string(model.modelName),fold, ...
        'VariableNames',{'phase','model','outer_fold'});
    audit=[prefix,detail];
    if isfield(model,'calibrationTraining')&&istable(model.calibrationTraining)
        training=model.calibrationTraining;
    elseif isfield(model.calibration,'crossfit')&&istable(model.calibration.crossfit)
        training=model.calibration.crossfit;
    end
    if ~isempty(training)
        n=height(training);
        prefix=table(repmat(string(phase),n,1), ...
            repmat(string(model.modelName),n,1),repmat(fold,n,1), ...
            'VariableNames',{'phase','model','outer_fold'});
        training=[prefix,training];
    end
end

function value=calibrationComparisonText(opts)
    if opts.calibrateComparators
        value="Primary and nonmechanics comparators use the same V4 calibration rule; LMCCL_V3, LMCCL_V2, legacy and CapacityOnly remain uncalibrated ablations";
    else
        value="Only the primary model uses V4 calibration; probability comparisons against uncalibrated comparators are pipeline comparisons, not isolated algorithm effects";
    end
end

function out=predictionRows(data,take,name,p,modePred,prob,capacity)
    X=data.X(take,:); T=data.Trace(take,:);
    n=height(X);
    out=table(string(X.record_id),string(T.configuration_id), ...
        double(T.grouped_cv_fold),repmat(string(name),n,1), ...
        double(data.yLoad(take)),double(p(:)), ...
        double(data.modeIdx(take)),double(modePred(:)), ...
        string(X.pgfrp_grade),string(X.gfs_stack_code), ...
        double(capacity(:,1)),double(capacity(:,2)),double(capacity(:,3)), ...
        NaN(n,1),NaN(n,1),'VariableNames',{'record_id','cfg_id', ...
        'fold','model','y_true','y_pred','mode_true','mode_pred', ...
        'pgfrp_grade','gfs_stack_code','C_bearing_kN', ...
        'C_shear_kN','C_net_kN','lower90','upper90'});
    for j=1:7, out.(sprintf('p_mode_%d',j))=double(prob(:,j)); end
end

function p=probabilityColumns(T)
    p=zeros(height(T),7);
    for j=1:7, p(:,j)=double(T.(sprintf('p_mode_%d',j))); end
end

function out=qaRows(data)
    items=["Number of unique record IDs";"Number of configuration groups"; ...
        "Distinct frozen outer folds";"No cross-fold configuration leakage"];
    vals=[numel(unique(string(data.X.record_id)));data.info.nGroups; ...
        numel(unique(data.fold));1];
    for j=1:7
        items(end+1,1)=sprintf('Mode %d specimens',j); %#ok<AGROW>
        vals(end+1,1)=sum(data.modeIdx==j); %#ok<AGROW>
    end
    out=table(items,vals,'VariableNames',{'Check','Value'});
end

function out=modelAvailabilityRows(includeToolbox,specs,disabledModels,calibrateComparators)
    Model=["LMCCL";"LMCCL_V3";"LMCCL_V2";"LMCCL_Legacy";"CapacityOnly";"Ridge";"KernelRBF";"KNN"; ...
        "MeanPrior";"RandomForest";"SVM_ECOC"; ...
        "GaussianProcess_ECOC";"BoostedTrees"];
    Family=["CalibratedLMCCL";"DecoupledLMCCL";"AdaptiveLMCCL";"LMCCL";"LMCCL";"Ridge";"KernelRBF";"KNN"; ...
        "MeanPrior";"RandomForest";"SVM_ECOC"; ...
        "GaussianProcess_ECOC";"BoostedTrees"];
    Requirement=[repmat("Base MATLAB",9,1); ...
        "Statistics Toolbox: TreeBagger"; ...
        "Statistics Toolbox: fitrsvm, fitcecoc, templateSVM"; ...
        "Statistics Toolbox: fitrgp, fitcecoc, templateSVM"; ...
        "Statistics Toolbox: fitrensemble, fitcensemble, templateTree"];
    Optional=[false(9,1);true(4,1)];
    Available=[true(9,1); ...
        statsFunctionsAvailable({'TreeBagger'}); ...
        statsFunctionsAvailable({'fitrsvm','fitcecoc','templateSVM'}); ...
        statsFunctionsAvailable({'fitrgp','fitcecoc','templateSVM'}); ...
        statsFunctionsAvailable({'fitrensemble','fitcensemble','templateTree'})];
    Requested=~Optional | logical(includeToolbox);
    Included=ismember(Model,string({specs.name}));
    Status=repmat("Included",numel(Model),1);
    Status(~Requested)="Disabled_by_option";
    Status(Requested & ~Available)="Missing_toolbox_or_API";
    Status(Requested & Available & ~Included)="Not_in_specification";
    Status(ismember(Model,string(disabledModels)))="Disabled_by_user";
    CalibrationProtocol=repmat("Common training-prior policy only",numel(Model),1);
    CalibrationProtocol(1)="V4 training-only grouped-OOF calibration";
    CalibrationProtocol(2:5)="Uncalibrated ablation; common training-prior policy";
    if calibrateComparators
        CalibrationProtocol(6:end)="V4 training-only grouped-OOF calibration";
    end
    out=table(Model,Family,Requirement,Optional,Requested,Available,Included,Status,CalibrationProtocol);
end

function tf=statsFunctionsAvailable(names)
    tf=true;
    try
        tf=logical(license('test','Statistics_Toolbox'));
    catch
        % Match the optional-model discovery rule in deployed MATLAB.
    end
    for j=1:numel(names)
        tf=tf && exist(names{j},'file')~=0;
    end
end

function value=shapReadmeValue(opts)
    if opts.computeShap
        value=string(sprintf([ ...
            'Exact grouped interventional SHAP for OOF %s; 5 physical groups, ', ...
            '32 coalitions, configuration-balanced outer-train background (cap %g)'], ...
            opts.shapModel,opts.shapBackgroundN));
    else
        value="Disabled by opts.computeShap=false";
    end
end

function out=shapMetadataRows(opts,audit)
    groups=gfrp_shap_groups();
    groupText=strjoin({groups.label},'; ');
    maxLoad=max(double(audit.MaxAbsAdditivityLoad_kN));
    maxMode=max(double(audit.MaxAbsAdditivityMode_prob));
    items=["Method";"Explained model";"Evaluation scope"; ...
        "Physical groups";"Number of coalitions";"Background population"; ...
        "Background cap per fold";"Derived geometry";"Load contribution unit"; ...
        "Mode contribution unit";"Maximum load additivity error"; ...
        "Maximum mode additivity error"];
    values=["Exact grouped interventional Shapley values"; ...
        string(opts.shapModel); ...
        "Five outer-fold OOF models; each record is explained only by its outer-training model"; ...
        string(groupText);"32"; ...
        "At most one deterministic representative per outer-training configuration"; ...
        string(opts.shapBackgroundN); ...
        "e_over_d and w_over_d are recomputed after every primitive-variable intervention"; ...
        "kN";"probability";string(sprintf('%.12g kN',maxLoad)); ...
        string(sprintf('%.12g',maxMode))];
    out=table(items,values,'VariableNames',{'Item','Value'});
end

function writeCaptions(idx,path)
    fid=fopen(path,'w');
    if fid<0, error('GFRP:CaptionFile','Cannot write %s',path); end
    cleaner=onCleanup(@()fclose(fid)); %#ok<NASGU>
    fprintf(fid,'# Figure captions\n\n');
    for i=1:height(idx)
        fprintf(fid,'## %s\n\n%s\n\n',idx.FigureID{i},idx.CaptionEN{i});
    end
end

function hash=sha256File(path)
    hash='UNAVAILABLE';
    if ~usejava('jvm'), return; end
    fid=fopen(path,'rb'); if fid<0, return; end
    cleaner=onCleanup(@()fclose(fid)); %#ok<NASGU>
    md=java.security.MessageDigest.getInstance('SHA-256');
    while ~feof(fid)
        bytes=fread(fid,1024*1024,'*uint8');
        md.update(typecast(bytes,'int8'));
    end
    hash=lower(reshape(dec2hex(typecast(md.digest(),'uint8'),2)',1,[]));
end
