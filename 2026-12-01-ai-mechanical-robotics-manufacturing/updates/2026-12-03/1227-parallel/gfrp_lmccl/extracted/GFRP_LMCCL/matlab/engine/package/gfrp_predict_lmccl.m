function [loadHat, modeProb, capacity] = gfrp_predict_lmccl(model, X)
%GFRP_PREDICT_LMCCL Predict load (kN), 7 mode probabilities, 3 capacities.
%   [loadHat, modeProb, capacity] = gfrp_predict_lmccl(model,X)
%   capacity columns: bearing, shear-out, net tension (kN).
%   modeProb columns: Mode 1 through Mode 7; no observed failure label is
%   read from X. Predictors outside training geometry are extrapolations.

if ~isstruct(model) || ~isscalar(model) ...
        || ~isfield(model,'params') || ~isfield(model,'preprocessing') ...
        || ~isfield(model,'options')
    error('LMCCL:Model', 'model must be returned by gfrp_fit_lmccl.');
end
f = gfrp_lmccl_features(X);
[capacity,logP0] = gfrp_lmccl_capacities( ...
    model.params.physics_unconstrained,f,model.options.t0_mm, ...
    model.options.softminPower);

z = scalePredictors(f.residualRaw, ...
    model.preprocessing.residual_center,model.preprocessing.residual_scale);
z = [ones(size(z,1),1),z];
b = model.params.residual_coef(:);
if size(z,2) ~= numel(b)
    error('LMCCL:Model', 'Residual coefficient or feature count changed.');
end
logMu = logP0 + model.params.max_log_correction*tanh(z*b);
loadHat = exp(logMu);

modalRaw = [log(capacity(:,1)./capacity(:,2)), ...
    log(capacity(:,1)./capacity(:,3)),f.residualRaw,logP0];
zMode = scalePredictors(modalRaw, ...
    model.preprocessing.modal_center,model.preprocessing.modal_scale);
zMode = [ones(size(zMode,1),1),zMode];
W = model.params.mode_coef;
if size(zMode,2) ~= size(W,1) || size(W,2) ~= 7
    error('LMCCL:Model', 'Mode head must return exactly seven classes.');
end
score = zMode*W;
score = bsxfun(@minus,score,max(score,[],2));
exponent = exp(score);
modeProb = bsxfun(@rdivide,exponent,sum(exponent,2));
modeProb = max(modeProb,realmin);
modeProb = bsxfun(@rdivide,modeProb,sum(modeProb,2));
if any(~isfinite(loadHat)) || any(loadHat<=0) || any(~isfinite(modeProb(:)))
    error('LMCCL:Prediction', 'A nonfinite prediction was detected.');
end
end

function z = scalePredictors(raw,center,scale)
if size(raw,2)~=numel(center) || numel(center)~=numel(scale) ...
        || any(scale<=0) || any(~isfinite(scale))
    error('LMCCL:Model', 'Stored training feature scaling is invalid.');
end
z = bsxfun(@rdivide,bsxfun(@minus,raw,center),scale);
z = min(8,max(-8,z));
end
