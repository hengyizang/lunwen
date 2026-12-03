function model=gfrp_fit_adaptive_lmccl(X,y,cls,cfg,groups)
%GFRP_FIT_ADAPTIVE_LMCCL Shared mechanical capacities, adaptive residual/head.
% All fitting, aggregation and scaling use this training partition only.
if nargin<5 || isempty(groups), groups=string((1:height(X))'); end
groups=string(groups(:)); y=double(y(:)); cls=double(cls(:));
if numel(groups)~=height(X), error('GFRP:AdaptiveGroups','Group size mismatch.'); end
physicsCfg=cfg; physicsCfg.group_id=groups;
if ~isfield(physicsCfg,'maxFunEvals'), physicsCfg.maxFunEvals=12000; end
if ~isfield(physicsCfg,'physicsRestarts'), physicsCfg.physicsRestarts=3; end
if ~isfield(physicsCfg,'maxModeIter'), physicsCfg.maxModeIter=900; end
core=gfrp_fit_mechanics_cached(X,y,cls,physicsCfg,groups);
if isfield(cfg,'useLegacyHead') && cfg.useLegacyHead
    model=struct('familyTag','AdaptiveLMCCL','core',core, ...
        'residual',struct('method','legacy'),'params',core.params,'audit',core.audit);
    model.audit.adaptive_version='2.0.0';
    model.audit.adaptive_fallback='Original shared-capacity model retained by inner CV';
    return;
end
[linearLoad,~,C]=gfrp_predict_lmccl(core,X);
f=gfrp_lmccl_features(X);
[~,logP0]=gfrp_lmccl_capacities(core.params.physics_unconstrained,f, ...
    core.options.t0_mm,core.options.softminPower);
R=gfrp_adaptive_features(X,C,logP0);
method=getopt(cfg,'residualMethod','linear');
res=struct('method',method);
if strcmp(method,'kernel')
    [names,~,g]=unique(groups,'stable');
    groupR=zeros(numel(names),size(R,2));
    for column=1:size(R,2)
        groupR(:,column)=accumarray(g,R(:,column),[],@mean);
    end
    res.center=mean(groupR,1); res.scale=std(groupR,0,1);
    res.scale(res.scale<1e-10)=1;
    Z=bsxfun(@rdivide,bsxfun(@minus,R,res.center),res.scale);
    Z=min(8,max(-8,Z));
    res.centers=bsxfun(@rdivide,bsxfun(@minus,groupR,res.center),res.scale);
    res.centers=min(8,max(-8,res.centers));
    target=log(y)-logP0;
    target=accumarray(g,target,[],@mean);
    res.mean=mean(target); target=target-res.mean;
    res.bandwidth=getopt(cfg,'residualBandwidth',1.5);
    res.lambda=getopt(cfg,'residualLambda',0.1);
    if res.bandwidth<=0 || res.lambda<=0
        error('GFRP:AdaptiveKernel','Require positive bandwidth/lambda.');
    end
    D=dist2(res.centers,res.centers)/size(Z,2);
    K=exp(-D/(2*res.bandwidth^2));
    res.alpha=(K+res.lambda*eye(size(K)))\target;
    res.rho=log1p(getopt(cfg,'kernelCorrectionFraction',0.5));
elseif ~strcmp(method,'linear')
    error('GFRP:AdaptiveResidual','Unknown residual method.');
end
headCfg=struct('method',getopt(cfg,'modeMethod','softmax'), ...
    'classPower',getopt(cfg,'classPower',0.35), ...
    'lambda',getopt(cfg,'headLambda',0.05), ...
    'kernelScale',getopt(cfg,'modeKernelScale',1.0), ...
    'priorMix',getopt(cfg,'priorMix',0.02), ...
    'temperature',getopt(cfg,'modeTemperature',1), ...
    'maxIter',getopt(cfg,'maxModeIter',1200));
head=gfrp_balanced_mode_head('fit',R,cls,groups,headCfg);
model=struct('familyTag','AdaptiveLMCCL','core',core,'residual',res, ...
    'balancedHead',head,'params',struct(),'audit',core.audit);
model.params.physics=core.params;
model.params.residual=res;
model.params.head=head;
model.audit.adaptive_version='2.0.0';
model.audit.residual_method=method;
model.audit.mode_probability_note='Class-weighted decision probabilities, not externally calibrated posteriors.';
model.audit.feature_count=size(R,2);
model.audit.training_group_count=numel(unique(groups));
end
function v=getopt(s,k,d)
v=d; if isfield(s,k), v=s.(k); end
end
function D=dist2(A,B)
D=max(0,bsxfun(@plus,sum(A.^2,2),sum(B.^2,2)')-2*(A*B'));
end
