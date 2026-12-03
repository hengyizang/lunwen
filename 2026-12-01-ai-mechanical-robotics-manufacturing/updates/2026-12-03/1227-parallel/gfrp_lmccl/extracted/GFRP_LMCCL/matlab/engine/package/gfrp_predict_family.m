function [loadHat,modeProb,capacity]=gfrp_predict_family(model,X)
%GFRP_PREDICT_FAMILY Always return n-by-3 mechanics capacities (NaN for baselines).
    if isfield(model,'familyTag') && strcmp(model.familyTag,'CalibratedLMCCL')
        % The nested base applies the shared probability policy exactly once.
        % Temperature is applied AFTER that policy. Never mix the prior again.
        [loadHat,modeProb,capacity]=gfrp_predict_family(model.baseModel,X);
        [loadHat,modeProb]=gfrp_v4_apply_calibration(loadHat,modeProb,model.calibration);
        return;
    elseif isfield(model,'familyTag') && strcmp(model.familyTag,'DecoupledLMCCL')
        [loadHat,modeProb,capacity]=gfrp_predict_decoupled_lmccl(model,X);
    elseif isfield(model,'familyTag') && strcmp(model.familyTag,'V3Task')
        [loadHat,modeProb,capacity]=gfrp_predict_v3_task(model,X);
    elseif isfield(model,'familyTag') && strcmp(model.familyTag,'AdaptiveLMCCL')
        [loadHat,modeProb,capacity]=gfrp_predict_adaptive_lmccl(model,X);
    elseif (isfield(model,'familyTag') && strcmp(model.familyTag,'LMCCL')) || ...
            (isfield(model,'modelName') && any(strcmp(model.modelName,{'LMCCL','CapacityOnly','LMCCL_Legacy'})))
        [loadHat,modeProb,capacity]=gfrp_predict_lmccl(model,X);
    else
        [loadHat,modeProb]=gfrp_predict_baseline(model,X);
        capacity=NaN(height(X),3);
    end
    loadHat=double(loadHat(:));
    if any(size(modeProb)~=[height(X),7])
        error('GFRP:ModeShape','Expected seven mode probability columns.');
    end
    modeProb=max(0,double(modeProb));
    if isfield(model,'probabilityPrior')
        modeProb=gfrp_probability_policy(modeProb,model.probabilityPrior,model.probabilityMix);
    else
        % Backward-compatible prediction for pre-v3 saved models.
        modeProb=modeProb./max(realmin,sum(modeProb,2));
    end
end
