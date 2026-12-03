function T=gfrp_optimizer_audit(model,phase,fold)
%GFRP_OPTIMIZER_AUDIT Make convergence visible, not implicit in fit completion.
T=table();
if isfield(model,'familyTag') && strcmp(model.familyTag,'CalibratedLMCCL')
    base=model.baseModel;base.modelName=model.modelName;
    T=gfrp_optimizer_audit(base,phase,fold);
    return;
end
if isfield(model,'familyTag') && strcmp(model.familyTag,'DecoupledLMCCL')
    a=model.loadModel;a.modelName=[model.modelName '__load'];
    b=model.modeModel;b.modelName=[model.modelName '__mode'];
    T=[gfrp_optimizer_audit(a,phase,fold);gfrp_optimizer_audit(b,phase,fold)];
    return;
end
if ~isfield(model,'audit') || ~isfield(model.audit,'physics_restart_audit_start_loss_exit_nfeval')
    return;
end
A=model.audit.physics_restart_audit_start_loss_exit_nfeval;
for j=1:size(A,1)
    row=table(string(model.modelName),string(phase),fold,A(j,1),A(j,2),A(j,3), ...
        A(j,4),A(j,3)>0,'VariableNames',{'model','phase','fold','restart', ...
        'objective','exitflag','function_evaluations','ConvergenceCertifiedBySolver'});
    if isempty(T),T=row;else,T=[T;row];end %#ok<AGROW>
end
end
