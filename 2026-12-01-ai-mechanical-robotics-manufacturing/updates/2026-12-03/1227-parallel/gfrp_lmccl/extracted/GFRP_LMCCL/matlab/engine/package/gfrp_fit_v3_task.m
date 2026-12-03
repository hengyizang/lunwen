function model=gfrp_fit_v3_task(task,X,y,cls,cfg,groups)
%GFRP_FIT_V3_TASK One independently selected load or mode predictor.
if nargin<6||isempty(groups),groups=string((1:height(X))');end
task=char(string(task));
if strcmp(task,'load')
    % Existing adaptive residual implementation; its probability head is
    % irrelevant to load selection, and never influences load parameters.
    if ~isfield(cfg,'modeMethod'),cfg.modeMethod='softmax';end
    if ~isfield(cfg,'classPower'),cfg.classPower=0;end
    engine=gfrp_fit_adaptive_lmccl(X,y,cls,cfg,groups);
elseif strcmp(task,'mode')
    core=gfrp_fit_mechanics_cached(X,y,cls,cfg,groups);
    approach=char(string(cfg.modeApproach));
    engine=struct('core',core,'approach',approach);
    if strcmp(approach,'balanced')
        f=gfrp_lmccl_features(X);
        [C,lp]=gfrp_lmccl_capacities(core.params.physics_unconstrained,f, ...
            core.options.t0_mm,core.options.softminPower);
        raw=gfrp_adaptive_features(X,C,lp);
        headCfg=struct('method',cfg.modeMethod,'classPower',cfg.classPower, ...
            'lambda',cfg.headLambda,'kernelScale',cfg.modeKernelScale, ...
            'priorMix',0,'temperature',cfg.modeTemperature,'maxIter',cfg.maxModeIter);
        engine.head=gfrp_balanced_mode_head('fit',raw,cls,groups,headCfg);
    elseif ~strcmp(approach,'legacy')
        error('GFRP:V3Mode','Unknown mode approach.');
    end
    engine.audit=core.audit;engine.params=core.params;
    if isfield(engine,'head'),engine.params.mode_head=engine.head;end
else
    error('GFRP:V3Task','task must be load or mode.');
end
model=struct('familyTag','V3Task','task',task,'engine',engine, ...
    'params',engine.params,'audit',engine.audit);
end
