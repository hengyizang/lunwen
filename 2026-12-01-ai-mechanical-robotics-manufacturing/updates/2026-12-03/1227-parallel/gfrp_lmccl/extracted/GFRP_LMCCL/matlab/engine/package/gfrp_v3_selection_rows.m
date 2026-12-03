function [T,M]=gfrp_v3_selection_rows(model,phase,fold)
%GFRP_V3_SELECTION_ROWS Readable task selection and candidate gate evidence.
T=table();M=table();
if isfield(model,'familyTag') && strcmp(model.familyTag,'CalibratedLMCCL')
    base=model.baseModel;base.modelName=model.modelName;
    [T,M]=gfrp_v3_selection_rows(base,phase,fold);
    return;
end
if ~isfield(model,'familyTag')||~strcmp(model.familyTag,'DecoupledLMCCL'),return;end
c=model.selectedCfg;a=c.selectionAudit;
for task=1:2
    if task==1
        q=c.loadCfg;name="load";index=a.selectedLoadIndex;
    else
        q=c.modeCfg;name="mode";index=a.selectedModeIndex;
    end
    residual="";approach="";head="";power=NaN;
    if isfield(q,'residualMethod'),residual=string(q.residualMethod);end
    if isfield(q,'modeApproach'),approach=string(q.modeApproach);end
    if isfield(q,'modeMethod'),head=string(q.modeMethod);end
    if isfield(q,'classPower'),power=q.classPower;end
    row=table(string(phase),fold,name,index,residual,approach,head,power, ...
        q.maxFunEvals,q.physicsRestarts,a.bestLegacyModeIndex,sum(a.modeEligible), ...
        'VariableNames',{'phase','fold','Task','SelectedIndex','Residual', ...
        'ModeApproach','Head','ClassPower','PhysicsMaxEval','Restarts', ...
        'BestLegacyModeIndex','EligibleModeCandidates'});
    if isempty(T),T=row;else,T=[T;row];end %#ok<AGROW>
end
for j=1:numel(a.modeCandidateMetrics)
    metric=a.modeCandidateMetrics(j);
    gate=a.gateAudit{j};reason=string(gate.reason);
    row=table(string(phase),fold,j,a.modeEligible(j),j==a.selectedModeIndex, ...
        metric.Accuracy,metric.MacroF1_7,metric.BalAcc_7,metric.LogLoss,metric.Brier, ...
        a.modeScores(j),reason,'VariableNames',{'phase','fold','Candidate', ...
        'Eligible','Selected','InnerAccuracy','InnerMacroF1_7','InnerBalAcc_7', ...
        'InnerLogLoss','InnerBrier','InnerModeScore','GateReason'});
    if isempty(M),M=row;else,M=[M;row];end %#ok<AGROW>
end
if ~isempty(T),T.model=repmat(string(model.modelName),height(T),1);end
if ~isempty(M),M.model=repmat(string(model.modelName),height(M),1);end
end
