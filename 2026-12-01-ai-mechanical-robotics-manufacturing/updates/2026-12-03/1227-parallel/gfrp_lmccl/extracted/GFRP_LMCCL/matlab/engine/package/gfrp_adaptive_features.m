function R=gfrp_adaptive_features(X,C,logP0)
%GFRP_ADAPTIVE_FEATURES Design-time inputs only, plus trained capacity margins.
% Composition, not a claim to resolve ply order. Ratios always recomputed.
f=gfrp_lmccl_features(X);
R=[f.residualRaw,log(f.tp),f.q(:,1), ...
    log(C(:,1)./C(:,2)),log(C(:,1)./C(:,3)),logP0];
if any(~isfinite(R(:))), error('GFRP:AdaptiveFeatures','Nonfinite features.'); end
end
