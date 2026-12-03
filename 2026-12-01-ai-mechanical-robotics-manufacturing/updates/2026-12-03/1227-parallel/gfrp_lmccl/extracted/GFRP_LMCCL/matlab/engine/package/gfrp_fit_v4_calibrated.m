function model=gfrp_fit_v4_calibrated(baseSpec,X,y,cls,cfg,groups,options)
%GFRP_FIT_V4_CALIBRATED Training-only grouped cross-fitted postprocessing.
% Every base OOF prediction excludes its configuration. By default its model
% configuration is also selected on that fold's training subset only.
% Cross-validation of the calibration gate is a training diagnostic, not an
% independent test: its base OOF predictions have overlapping training sets.
% The untouched outer fold evaluates the entire selection+calibration rule.
if nargin<7||isempty(options),options=struct();end
if nargin<6||isempty(groups),groups=string((1:height(X))');end
if ~isstruct(options)||~isscalar(options)||~isstruct(baseSpec)||~isscalar(baseSpec)
    error('GFRP:V4Fit:Options','Scalar base specification and options required.');
end
if strcmp(baseSpec.family,'CalibratedLMCCL')
    error('GFRP:V4Fit:Recursion','Supply an unwrapped base specification.');
end
defaults=struct('folds',3,'selectionFolds',3,'nestedSelection',true,'seed',0);
names=fieldnames(defaults);
for j=1:numel(names)
    if ~isfield(options,names{j}),options.(names{j})=defaults.(names{j});end
end
for name={'folds','selectionFolds'}
    value=options.(name{1});
    if ~isnumeric(value)||~isreal(value)||~isscalar(value)||~isfinite(value)||value<2||value~=floor(value)
        error('GFRP:V4Fit:Folds','Calibration and selection folds must be integers >=2.');
    end
end
if ~isscalar(options.nestedSelection)|| ...
        ~(islogical(options.nestedSelection)||isnumeric(options.nestedSelection))|| ...
        ~ismember(double(options.nestedSelection),[0,1])
    error('GFRP:V4Fit:Nested','nestedSelection must be a scalar logical.');
end
groups=string(groups(:));y=double(y(:));cls=double(cls(:));
if ~istable(X)||height(X)~=numel(y)||numel(cls)~=numel(y)|| ...
        numel(groups)~=numel(y)||isempty(y)||any(~isfinite(y))||any(y<=0)
    error('GFRP:V4Fit:Inputs','Aligned positive training loads required.');
end
engineOptions=rmfield(options,names);
engineOptions=gfrp_v4_calibration_options(engineOptions);
% A one-group dataset cannot supply configuration-held-out predictions.
if numel(unique(groups))<2
    error('GFRP:V4Fit:Groups','At least two training configurations required.');
end
[fold,splitAudit]=gfrp_group_folds(groups,cls,options.folds,options.seed);
oofLoad=NaN(numel(y),1);oofProb=NaN(numel(y),7);
reselected=false(numel(y),1);loadIndex=NaN(numel(y),1);modeIndex=NaN(numel(y),1);
for k=1:splitAudit.actual_folds
    tr=fold~=k;va=fold==k;foldCfg=cfg;
    if options.nestedSelection && numel(unique(groups(tr)))>=2
        [foldCfg,~]=gfrp_select_config(baseSpec,X(tr,:),y(tr),cls(tr), ...
            groups(tr),options.selectionFolds);
        reselected(va)=true;
    elseif options.nestedSelection
        % Never reuse an all-training selected cfg when reselection is
        % impossible. Use a fixed first candidate on this tiny subset.
        foldCfg=firstConfiguration(baseSpec);
    end
    fit=gfrp_fit_family(baseSpec,X(tr,:),y(tr),cls(tr),foldCfg,groups(tr));
    [oofLoad(va),oofProb(va,:)]=gfrp_predict_family(fit,X(va,:));
    if isfield(foldCfg,'selectionAudit')
        loadIndex(va)=foldCfg.selectionAudit.selectedLoadIndex;
        modeIndex(va)=foldCfg.selectionAudit.selectedModeIndex;
    end
end
cal=gfrp_v4_calibration(y,oofLoad,cls,oofProb,groups,fold,engineOptions);
cal.audit.nested_base_selection=logical(options.nestedSelection);
cal.audit.base_oof_all_folds_reselected=all(reselected);
cal.audit.base_selection_folds=options.selectionFolds;
cal.audit.base_calibration_folds=splitAudit.actual_folds;
cal.audit.base_oof_scope='Training-only configuration-held-out predictions';
cal.audit.gate_scope='Training diagnostic on dependent cross-fitted base predictions; not external validation';
base=gfrp_fit_family(baseSpec,X,y,cls,cfg,groups);
if ~isfield(base,'params'),base.params=struct();end
if ~isfield(base,'audit'),base.audit=struct();end
training=cal.crossfit;
training.cfg_id=groups;training.calibration_fold=fold;
if ismember('record_id',X.Properties.VariableNames)
    training.record_id=string(X.record_id);
else
    training.record_id=string((1:height(X))');
end
training.y_true=y;training.mode_true=cls;training.base_load_oof=oofLoad;
training.base_cfg_reselected=reselected;
training.base_selected_load_index=loadIndex;training.base_selected_mode_index=modeIndex;
for j=1:7,training.(sprintf('base_p_mode_%d',j))=oofProb(:,j);end
params=base.params;params.v4_calibration=cal.audit;
model=struct('familyTag','CalibratedLMCCL','modelName',baseSpec.name, ...
    'selectedCfg',cfg,'baseModel',base,'calibration',cal, ...
    'calibrationTraining',training,'params',params,'audit',base.audit);
model.audit.version='4.0.0';
model.audit.point_intervals='No intervals for refitted point model; separate proper-training conformal audit required.';
end

function cfg=firstConfiguration(spec)
cfg=spec.candidates{1};
if strcmp(spec.family,'DecoupledLMCCL')
    cfg=struct('loadCfg',cfg.loadCandidates{1},'modeCfg',cfg.modeCandidates{1});
end
end
