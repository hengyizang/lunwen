function [cfg,rows]=gfrp_select_config(spec,X,y,modeIdx,groups,K)
%GFRP_SELECT_CONFIG Train-only grouped inner CV; lower score is better.
    if nargin<6, K=3; end
    if any(strcmp(spec.family,{'DecoupledLMCCL','CalibratedLMCCL'}))
        [cfg,rows]=gfrp_select_decoupled(spec,X,y,modeIdx,groups,K);
        return;
    end
    [fold,foldAudit]=gfrp_group_folds(groups,modeIdx,K);
    K=foldAudit.actual_folds;
    rows=table(); avg=NaN(numel(spec.candidates),1);
    for ci=1:numel(spec.candidates)
        cfgCandidate=spec.candidates{ci}; scores=NaN(K,1);
        oofLoad=NaN(numel(y),1); oofProb=NaN(numel(y),7);
        for k=1:K
            itrain=fold~=k; ival=fold==k;
            m=gfrp_fit_family(spec,X(itrain,:),y(itrain),modeIdx(itrain), ...
                cfgCandidate,groups(itrain));
            [p,prob]=gfrp_predict_family(m,X(ival,:));
            oofLoad(ival)=p; oofProb(ival,:)=prob;
            [me,~,~]=gfrp_metrics(y(ival),p,modeIdx(ival),prob,spec.name,k);
            scores(k)=gfrp_selection_score(me,y(itrain));
            t0Text="";
            if isfield(cfgCandidate,'t0_mm')
                t0Text=string(sprintf('%.12g',cfgCandidate.t0_mm));
            end
            r=table(string(spec.name),ci,k,sum(itrain),sum(ival), ...
                me.MAE,me.MacroF1,scores(k),string(jsonencode(cfgCandidate)),t0Text,NaN, ...
                'VariableNames',{'model','candidate','inner_fold','nTrain','nValidation', ...
                'MAE','MacroF1','score','configuration','t0_mm_text', ...
                'candidate_pooled_score'});
            if isempty(rows), rows=r; else, rows=[rows;r]; end %#ok<AGROW>
        end
        [pooled,~,~]=gfrp_metrics(y,oofLoad,modeIdx,oofProb,spec.name,0);
        avg(ci)=gfrp_selection_score(pooled,y);
        rows.candidate_pooled_score(rows.candidate==ci)=avg(ci);
    end
    [~,ix]=min(avg); cfg=spec.candidates{ix};
end
