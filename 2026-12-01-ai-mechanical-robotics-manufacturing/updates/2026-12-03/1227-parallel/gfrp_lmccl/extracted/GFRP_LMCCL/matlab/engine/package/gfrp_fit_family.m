function model=gfrp_fit_family(spec,X,yLoad,modeIdx,cfg,groups)
%GFRP_FIT_FAMILY One interface for mechanics model and comparators.
    if nargin<6, groups=[]; end
    if strcmp(spec.family,'CalibratedLMCCL')
        baseSpec=spec;baseSpec.family='DecoupledLMCCL';
        model=gfrp_fit_v4_calibrated(baseSpec,X,yLoad,modeIdx,cfg,groups,struct());
        return;
    elseif strcmp(spec.family,'DecoupledLMCCL')
        model=gfrp_fit_decoupled_lmccl(X,yLoad,modeIdx,cfg,groups);
    elseif strcmp(spec.family,'V3Load')
        model=gfrp_fit_v3_task('load',X,yLoad,modeIdx,cfg,groups);
    elseif strcmp(spec.family,'V3Mode')
        model=gfrp_fit_v3_task('mode',X,yLoad,modeIdx,cfg,groups);
    elseif strcmp(spec.family,'AdaptiveLMCCL')
        model=gfrp_fit_adaptive_lmccl(X,yLoad,modeIdx,cfg,groups);
    elseif strcmp(spec.family,'LMCCL')
        fitCfg=cfg;
        if nargin>=6 && ~isempty(groups), fitCfg.group_id=string(groups(:)); end
        model=gfrp_fit_lmccl(X,yLoad,modeIdx,fitCfg);
    else
        model=gfrp_fit_baseline(spec.family,X,yLoad,modeIdx,cfg);
    end
    model.modelName=spec.name;
    if ~isfield(model,'familyTag'), model.familyTag=spec.family; end
    model.selectedCfg=cfg;
    model.probabilityPrior=gfrp_probability_prior(modeIdx,groups,0.5);
    model.probabilityMix=0.02;
end
