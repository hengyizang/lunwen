function ci=gfrp_group_bootstrap(predTbl,comparators,nBoot,seed)
%GFRP_GROUP_BOOTSTRAP Paired configuration bootstrap of OOF differences.
%   Delta = LMCCL minus comparator. Negative load delta favours LMCCL;
%   positive MacroF1 delta favours LMCCL. Descriptive model-comparison CIs
%   condition on these candidates and the prespecified grouped CV.
    if nargin<3 || isempty(nBoot), nBoot=2000; end
    if nargin<4, seed=20260927; end
    primary=predTbl(string(predTbl.model)=="LMCCL",:);
    if isempty(primary), error('GFRP:Bootstrap','LMCCL OOF rows required.'); end
    groups=unique(string(primary.cfg_id),'stable'); ng=numel(groups);
    state=rng; cleanup=onCleanup(@()rng(state)); rng(seed,'twister'); %#ok<NASGU>
    ci=table();
    for j=1:numel(comparators)
        name=string(comparators{j});
        comp=predTbl(string(predTbl.model)==name,:);
        [yes,loc]=ismember(string(primary.record_id),string(comp.record_id));
        if ~all(yes) || height(primary)~=height(comp)
            error('GFRP:Bootstrap','Unpaired OOF records for %s.',name);
        end
        comp=comp(loc,:);
        e1=abs(double(primary.y_pred)-double(primary.y_true));
        e2=abs(double(comp.y_pred)-double(primary.y_true));
        [~,g]=ismember(string(primary.cfg_id),groups);
        bootMAE=zeros(nBoot,1); bootF1=zeros(nBoot,1);
        p1=zeros(height(primary),7); p2=p1;
        for k=1:7
            p1(:,k)=double(primary.(sprintf('p_mode_%d',k)));
            p2(:,k)=double(comp.(sprintf('p_mode_%d',k)));
        end
        for b=1:nBoot
            sampled=randi(ng,ng,1);
            multiplicity=accumarray(sampled,1,[ng,1]);
            ids=repelem((1:height(primary))',multiplicity(g));
            bootMAE(b)=mean(e1(ids)-e2(ids));
            [m1,~,~]=gfrp_metrics(double(primary.y_true(ids)), ...
                double(primary.y_pred(ids)),double(primary.mode_true(ids)), ...
                p1(ids,:),'LMCCL',0);
            [m2,~,~]=gfrp_metrics(double(comp.y_true(ids)), ...
                double(comp.y_pred(ids)),double(comp.mode_true(ids)), ...
                p2(ids,:),char(name),0);
            bootF1(b)=m1.MacroF1_7-m2.MacroF1_7;
        end
        x=sort(bootMAE); z=sort(bootF1);
        lo=max(1,ceil(.025*nBoot)); hi=min(nBoot,ceil(.975*nBoot));
        r=table(name,mean(e1-e2),x(lo),x(hi),mean(bootF1),z(lo),z(hi), ...
            nBoot,ng,'VariableNames',{'Comparator','DeltaMAE','MAE_CI_Lower', ...
            'MAE_CI_Upper','DeltaMacroF1_7_BootMean','F1_CI_Lower', ...
            'F1_CI_Upper','N_Bootstrap','N_Configurations'});
        if isempty(ci), ci=r; else, ci=[ci;r]; end %#ok<AGROW>
    end
end
