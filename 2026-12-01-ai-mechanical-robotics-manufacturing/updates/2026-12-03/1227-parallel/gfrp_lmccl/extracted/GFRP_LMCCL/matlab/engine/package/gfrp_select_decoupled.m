function [cfg,rows]=gfrp_select_decoupled(spec,X,y,modeIdx,groups,K)
%GFRP_SELECT_DECOUPLED Independent load/head selection using grouped inner OOF.
% spec.candidates{1}.loadCandidates and .modeCandidates are cell arrays of
% fitting configurations. The two tasks use IDENTICAL inner partitions.
% Load fits dispatch as V3Load; classifier fits dispatch as V3Mode.
% All probability policy fitting is performed by gfrp_fit_family on train.
%
% Load score: MAE/median(train y) + .25*RMSE/median(train y).
% Mode score: 1-F1_fixed7 + .10*Brier + .05*LogLoss/log(7).
% New heads must pass an INNER-OOF gate against the best legacy head.
% This method does not inspect or promise improvements on outer-test data.
if nargin<6||isempty(K),K=3;end
if ~isstruct(spec)||~isscalar(spec)||~isfield(spec,'candidates')|| ...
        ~iscell(spec.candidates)||numel(spec.candidates)~=1
    error('GFRP:V3Select:Spec','Need one decoupled candidate-space structure.');
end
space=spec.candidates{1};
if ~isstruct(space)||~isscalar(space)||~isfield(space,'loadCandidates')|| ...
        ~isfield(space,'modeCandidates')||~iscell(space.loadCandidates)|| ...
        ~iscell(space.modeCandidates)||isempty(space.loadCandidates)|| ...
        isempty(space.modeCandidates)
    error('GFRP:V3Select:Candidates','Nonempty load/mode candidate cells required.');
end
gate=struct();if isfield(space,'modeGate'),gate=space.modeGate;end
y=double(y(:));modeIdx=double(modeIdx(:));groups=string(groups(:));
if ~istable(X)||height(X)~=numel(y)||numel(modeIdx)~=numel(y)|| ...
        numel(groups)~=numel(y)||any(~isfinite(y))||any(y<=0)
    error('GFRP:V3Select:Inputs','Need aligned finite positive loads and training rows.');
end
[fold,foldAudit]=gfrp_group_folds(groups,modeIdx,K);
K=foldAudit.actual_folds;
rows=table();
loadMetrics=struct([]);modeMetrics=struct([]);
loadScore=NaN(numel(space.loadCandidates),1);
modeScore=NaN(numel(space.modeCandidates),1);

for task=1:2
    if task==1
        candidates=space.loadCandidates;family='V3Load';taskName='load';offset=0;
    else
        candidates=space.modeCandidates;family='V3Mode';taskName='mode';offset=1000;
    end
    localSpec=struct('name',spec.name,'family',family);
    for ci=1:numel(candidates)
        candidate=candidates{ci};
        if ~isstruct(candidate)||~isscalar(candidate)
            error('GFRP:V3Select:Candidate','Every fitting configuration must be scalar struct.');
        end
        oofLoad=NaN(numel(y),1);oofProb=NaN(numel(y),7);
        candidateID=offset+ci;
        for k=1:K
            tr=fold~=k;va=fold==k;
            model=gfrp_fit_family(localSpec,X(tr,:),y(tr),modeIdx(tr),candidate,groups(tr));
            [p,P]=gfrp_predict_family(model,X(va,:));
            oofLoad(va)=p;oofProb(va,:)=P;
            [m,~,~]=gfrp_metrics(y(va),p,modeIdx(va),P,spec.name,k);
            if task==1,score=loadCriterion(m,y(tr));else,score=modeCriterion(m);end
            t0Text="";
            if isfield(candidate,'t0_mm')
                t0Text=string(sprintf('%.12g',candidate.t0_mm));
            end
            description=struct('task',taskName,'config',candidate);
            row=table(string(spec.name),candidateID,k,sum(tr),sum(va),m.MAE, ...
                m.MacroF1,score,string(jsonencode(description)),t0Text,NaN, ...
                'VariableNames',{'model','candidate','inner_fold','nTrain','nValidation', ...
                'MAE','MacroF1','score','configuration','t0_mm_text','candidate_pooled_score'});
            if isempty(rows),rows=row;else,rows=[rows;row];end %#ok<AGROW>
        end
        [pooled,~,~]=gfrp_metrics(y,oofLoad,modeIdx,oofProb,spec.name,0);
        if task==1
            loadScore(ci)=loadCriterion(pooled,y);
            if isempty(loadMetrics)
                loadMetrics=gfrp_metric_struct_array(pooled,numel(space.loadCandidates));
            end
            loadMetrics(ci)=table2struct(pooled); %#ok<AGROW>
            score=loadScore(ci);
        else
            modeScore(ci)=modeCriterion(pooled);
            if isempty(modeMetrics)
                modeMetrics=gfrp_metric_struct_array(pooled,numel(space.modeCandidates));
            end
            modeMetrics(ci)=table2struct(pooled); %#ok<AGROW>
            score=modeScore(ci);
        end
        rows.candidate_pooled_score(rows.candidate==candidateID)=score;
    end
end

[~,loadIndex]=min(loadScore);
legacy=false(numel(space.modeCandidates),1);
for ci=1:numel(space.modeCandidates)
    c=space.modeCandidates{ci};
    legacy(ci)=isfield(c,'modeApproach')&&strcmpi(char(c.modeApproach),'legacy');
end
if ~any(legacy)
    error('GFRP:V3Select:LegacyRequired', ...
        'At least one legacy mode-head candidate is required as the gate reference.');
end
legacyIndices=find(legacy);
[~,j]=min(modeScore(legacyIndices));referenceIndex=legacyIndices(j);
eligible=legacy;gateAudit=cell(numel(modeMetrics),1);
for ci=1:numel(modeMetrics)
    if legacy(ci)
        gateAudit{ci}=struct('Eligible',true,'reason','Legacy candidate retained');
    else
        [eligible(ci),gateAudit{ci}]=gfrp_v3_mode_gate( ...
            modeMetrics(ci),modeMetrics(referenceIndex),gate);
    end
end
admissible=find(eligible);
[~,j]=min(modeScore(admissible));modeIndex=admissible(j);

cfg=struct();
cfg.loadCfg=space.loadCandidates{loadIndex};
cfg.modeCfg=space.modeCandidates{modeIndex};
cfg.selectionAudit=struct('version','3.0.1','scope','Training-only grouped inner OOF', ...
    'selectedLoadIndex',loadIndex,'selectedModeIndex',modeIndex, ...
    'bestLegacyModeIndex',referenceIndex,'loadScores',loadScore(:).', ...
    'modeScores',modeScore(:).','modeEligible',eligible(:).', ...
    'loadCandidateMetrics',loadMetrics,'modeCandidateMetrics',modeMetrics, ...
    'gateAudit',{gateAudit},'foldAudit',foldAudit, ...
    'loadObjective','MAE/median(y)+0.25*RMSE/median(y)', ...
    'modeObjective','1-MacroF1_7+0.10*Brier+0.05*LogLoss/log(7)');
end

function value=loadCriterion(metrics,y)
scale=max(realmin,median(double(y(:))));
value=(metrics.MAE+.25*metrics.RMSE)/scale;
end

function value=modeCriterion(metrics)
value=1-metrics.MacroF1_7+.10*metrics.Brier+.05*metrics.LogLoss/log(7);
end
