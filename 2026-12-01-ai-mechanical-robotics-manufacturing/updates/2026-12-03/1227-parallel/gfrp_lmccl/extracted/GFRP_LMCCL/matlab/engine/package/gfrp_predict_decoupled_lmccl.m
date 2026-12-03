function [p,P,C]=gfrp_predict_decoupled_lmccl(model,X)
%GFRP_PREDICT_DECOUPLED_LMCCL No measured response is needed at inference.
[p,~,C]=gfrp_predict_v3_task(model.loadModel,X);
[~,P,~]=gfrp_predict_v3_task(model.modeModel,X);
end
