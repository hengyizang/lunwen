function [p,P,C]=gfrp_predict_v3_task(model,X)
%GFRP_PREDICT_V3_TASK Raw outputs; common final smoothing is applied once
% by gfrp_predict_family, not repeatedly inside a composite predictor.
if strcmp(model.task,'load')
    [p,P,C]=gfrp_predict_adaptive_lmccl(model.engine,X);
else
    e=model.engine;[p,P,C]=gfrp_predict_lmccl(e.core,X);
    if strcmp(e.approach,'balanced')
        f=gfrp_lmccl_features(X);
        [~,lp]=gfrp_lmccl_capacities(e.core.params.physics_unconstrained,f, ...
            e.core.options.t0_mm,e.core.options.softminPower);
        R=gfrp_adaptive_features(X,C,lp);
        P=gfrp_balanced_mode_head('predict',e.head,R);
    end
end
end
