function [p,P,C]=gfrp_predict_adaptive_lmccl(model,X)
%GFRP_PREDICT_ADAPTIVE_LMCCL Positive loads and coherent seven-class output.
[p,~,C]=gfrp_predict_lmccl(model.core,X);
if strcmp(model.residual.method,'legacy')
    [p,P,C]=gfrp_predict_lmccl(model.core,X);
    return;
end
f=gfrp_lmccl_features(X);
[~,logP0]=gfrp_lmccl_capacities(model.core.params.physics_unconstrained, ...
    f,model.core.options.t0_mm,model.core.options.softminPower);
R=gfrp_adaptive_features(X,C,logP0);
r=model.residual;
if strcmp(r.method,'kernel')
    Z=bsxfun(@rdivide,bsxfun(@minus,R,r.center),r.scale);
    Z=min(8,max(-8,Z));
    D=max(0,bsxfun(@plus,sum(Z.^2,2),sum(r.centers.^2,2)')-2*(Z*r.centers'))/size(Z,2);
    raw=r.mean+exp(-D/(2*r.bandwidth^2))*r.alpha;
    delta=r.rho*tanh(raw/max(r.rho,realmin));
    p=exp(logP0+delta);
end
[P,~]=gfrp_balanced_mode_head('predict',model.balancedHead,R);
if any(~isfinite(p)) || any(p<=0) || any(~isfinite(P(:)))
    error('GFRP:AdaptivePredict','Invalid prediction.');
end
end
