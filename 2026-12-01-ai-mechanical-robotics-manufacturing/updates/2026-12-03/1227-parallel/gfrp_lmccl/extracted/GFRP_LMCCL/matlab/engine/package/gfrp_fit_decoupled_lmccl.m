function model=gfrp_fit_decoupled_lmccl(X,y,cls,cfg,groups)
%GFRP_FIT_DECOUPLED_LMCCL Task-adaptive mechanics-guided dual-output model.
% Selected load and mode capacity maps can differ. No shared-gradient claim.
if ~isfield(cfg,'loadCfg')||~isfield(cfg,'modeCfg')
    error('GFRP:V3Configuration','Run grouped decoupled selection before fitting.');
end
if nargin<5||isempty(groups),groups=string((1:height(X))');end
L=gfrp_fit_v3_task('load',X,y,cls,cfg.loadCfg,groups);
M=gfrp_fit_v3_task('mode',X,y,cls,cfg.modeCfg,groups);
model=struct('familyTag','DecoupledLMCCL','loadModel',L,'modeModel',M, ...
    'params',struct('load',L.params,'mode',M.params),'audit',L.audit);
model.audit.mode_physics_solver_exitflag=M.audit.physics_solver_exitflag;
model.audit.version='3.0.1';
model.audit.capacity_output_note='Returned capacities belong to load task; mode task may use another trained map.';
if isfield(cfg,'selectionAudit')
    model.params.task_selection=cfg.selectionAudit;
end
end
