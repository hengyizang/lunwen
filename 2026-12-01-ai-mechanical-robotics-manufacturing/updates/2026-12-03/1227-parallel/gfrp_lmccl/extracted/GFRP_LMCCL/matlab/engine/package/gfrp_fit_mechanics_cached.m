function model=gfrp_fit_mechanics_cached(X,y,cls,cfg,groups)
%GFRP_FIT_MECHANICS_CACHED Reuse only EXACTLY identical training problems.
% Cache keys include full predictors, targets, labels, groups and every
% option read by gfrp_fit_lmccl. Never matches across held-out partitions.
% Clear functions resets the bounded in-memory cache; no disk cache.
persistent cache
if isempty(cache),cache=cell(0,1);end
if nargin<5||isempty(groups),groups=string((1:height(X))');end
groups=string(groups(:));y=double(y(:));cls=double(cls(:));
keys={'lambdaPhysics','lambdaResidual','lambdaMode','t0_mm', ...
    'maxCorrectionFraction','maxFunEvals','physicsRestarts','maxModeIter', ...
    'disableResidual','studentScale'};
c=struct();
for j=1:numel(keys),if isfield(cfg,keys{j}),c.(keys{j})=cfg.(keys{j});end,end
for j=1:numel(cache)
    q=cache{j};
    if isequaln(c,q.cfg)&&isequaln(groups,q.groups)&&isequaln(y,q.y)&& ...
            isequaln(cls,q.cls)&&isequaln(X,q.X)
        model=q.model;model.audit.exact_training_cache_hit=true;return
    end
end
fitCfg=c;fitCfg.group_id=groups;
model=gfrp_fit_lmccl(X,y,cls,fitCfg);
model.audit.exact_training_cache_hit=false;
q=struct('X',X,'y',y,'cls',cls,'groups',groups,'cfg',c,'model',model);
cache{end+1}=q;
if numel(cache)>24,cache=cache(end-23:end);end
end
