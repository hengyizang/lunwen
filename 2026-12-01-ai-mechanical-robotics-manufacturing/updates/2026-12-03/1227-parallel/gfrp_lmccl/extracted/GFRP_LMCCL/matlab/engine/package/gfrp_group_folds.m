function [fold,audit] = gfrp_group_folds(groups,yMode,K,seed)
%GFRP_GROUP_FOLDS Size-balanced configuration-disjoint stratification.
% Larger configurations are placed first. Record count is balanced before
% class count; constrained exchanges improve feasible minority coverage.
% Optional SEED randomises ties only; default 0 preserves stable order.
% AUDIT reports actual K, counts, absent modes and size-balance diagnostics.
% Requested K is capped at group count, with warning. One-group CV errors.
if nargin<4 || isempty(seed), seed=0; end
if nargin<3 || isempty(K), K=3; end
if ~(isscalar(K) && isnumeric(K) && isfinite(K) && K==floor(K) && K>=2)
    error('GFRP:Groups:FoldCount','K must be a finite integer >=2.');
end
if ~(isscalar(seed) && isnumeric(seed) && isfinite(seed) && ...
        seed==floor(seed) && seed>=0 && seed<=2^32-1)
    error('GFRP:Groups:Seed','seed must be an integer in [0,2^32-1].');
end
groups=string(groups(:)); yMode=double(yMode(:));
if isempty(groups) || numel(groups)~=numel(yMode) || ...
        any(ismissing(groups)) || any(strlength(strtrim(groups))==0) || ...
        any(~isfinite(yMode)) || any(yMode~=floor(yMode)) || ...
        any(yMode<1 | yMode>7)
    error('GFRP:Groups:Input', ...
        'Require paired nonmissing group IDs and integer mode labels 1..7.');
end
[names,~,g]=unique(groups,'stable'); ng=numel(names); requestedK=K;
if ng<2
    error('GFRP:Groups:Insufficient','At least two configurations required.');
end
if K>ng
    K=ng;
    warning('GFRP:Groups:FoldCountCapped', ...
        'Requested %d folds but only %d groups; using %d.',requestedK,ng,K);
end
counts=accumarray(g,1,[ng,1]); histo=zeros(ng,7);
for c=1:7
    histo(:,c)=accumarray(g,double(yMode==c),[ng,1]);
end
classGroupSupport=sum(histo>0,1);
rarity=(histo>0)*(1./max(1,classGroupSupport)).';
tie=(1:ng).'; foldTie=(1:K).';
if seed~=0
    state=rng; restoreRng=onCleanup(@()rng(state)); %#ok<NASGU>
    rng(seed,'twister'); tie=rand(ng,1); foldTie=rand(K,1);
end
[~,order]=sortrows([-counts,-rarity,tie],[1 2 3]);
nFold=zeros(K,1); nGroupFold=zeros(K,1); classFold=zeros(K,7);
gf=zeros(ng,1); maxGroups=ceil(ng/K); classTarget=sum(histo,1)/K;
for ii=1:ng
    ix=order(ii);
    eligible=find(nGroupFold<maxGroups);
    least=min(nFold(eligible));
    eligible=eligible(nFold(eligible)==least);
    scores=zeros(numel(eligible),1);
    for j=1:numel(eligible)
        k=eligible(j);
        % Global objective INCREMENT, not distance of one tentative fold
        % from its final target (the latter caused pathological imbalance).
        old=(classFold(k,:)-classTarget)./max(1,classTarget);
        new=(classFold(k,:)+histo(ix,:)-classTarget)./max(1,classTarget);
        scores(j)=sum(new.^2-old.^2)+1e-3*nGroupFold(k);
    end
    [~,which]=sortrows([scores,foldTie(eligible)],[1 2]);
    k=eligible(which(1));
    gf(ix)=k; nFold(k)=nFold(k)+counts(ix);
    nGroupFold(k)=nGroupFold(k)+1;
    classFold(k,:)=classFold(k,:)+histo(ix,:);
end
% Same-fold group counts are preserved by swaps. Only record-balanced
% partitions are accepted. Feasibility is based on distinct groups, not rows.
recordGapLimit=max(max(counts),max(nFold)-min(nFold));
feasible=classGroupSupport>=K;
current=partitionCost(nFold,classFold,classTarget,feasible);
for pass=1:10
    bestGain=1e-10; best=[];
    for ia=1:ng-1
        a=order(ia); fa=gf(a);
        for ib=ia+1:ng
            b=order(ib); fb=gf(b);
            if fa==fb, continue; end
            trialN=nFold;
            trialN(fa)=trialN(fa)-counts(a)+counts(b);
            trialN(fb)=trialN(fb)-counts(b)+counts(a);
            if max(trialN)-min(trialN)>recordGapLimit, continue; end
            trialC=classFold;
            trialC(fa,:)=trialC(fa,:)-histo(a,:)+histo(b,:);
            trialC(fb,:)=trialC(fb,:)-histo(b,:)+histo(a,:);
            value=partitionCost(trialN,trialC,classTarget,feasible);
            gain=current-value;
            if gain>bestGain, bestGain=gain; best=[a,b]; end %#ok<AGROW>
        end
    end
    if isempty(best), break; end
    a=best(1); b=best(2); fa=gf(a); fb=gf(b);
    nFold(fa)=nFold(fa)-counts(a)+counts(b);
    nFold(fb)=nFold(fb)-counts(b)+counts(a);
    classFold(fa,:)=classFold(fa,:)-histo(a,:)+histo(b,:);
    classFold(fb,:)=classFold(fb,:)-histo(b,:)+histo(a,:);
    gf(a)=fb; gf(b)=fa;
    current=partitionCost(nFold,classFold,classTarget,feasible);
end
fold=gf(g);
audit=struct('requested_folds',requestedK,'actual_folds',K,'seed',seed, ...
    'n_records',numel(groups),'n_configurations',ng, ...
    'records_per_fold',nFold(:).','configurations_per_fold',nGroupFold(:).', ...
    'class_counts_by_fold',classFold, ...
    'class_configuration_support',classGroupSupport, ...
    'classes_feasible_in_every_test_fold',find(feasible), ...
    'record_gap',max(nFold)-min(nFold), ...
    'max_configuration_size',max(counts));
audit.missing_test_classes_by_fold=arrayfun( ...
    @(k)find(classFold(k,:)==0),(1:K).','UniformOutput',false);
audit.size_balanced=audit.record_gap<=max(counts);
audit.all_folds_nonempty=all(nGroupFold>0);
audit.configuration_disjoint=true;
audit.method='Largest-group-first record balance and class-balance exchanges';
if any(nFold==0) || any(gf<1) || any(gf>K)
    error('GFRP:Groups:Internal','Configuration partition integrity failed.');
end
end

function cost=partitionCost(nFold,classFold,target,feasible)
scaled=bsxfun(@rdivide,bsxfun(@minus,classFold,target),max(1,target));
missing=sum(sum(classFold(:,feasible)==0));
sizePenalty=sum((nFold-mean(nFold)).^2)/max(1,mean(nFold)^2);
cost=20*missing+sum(scaled(:).^2)+0.1*sizePenalty;
end
