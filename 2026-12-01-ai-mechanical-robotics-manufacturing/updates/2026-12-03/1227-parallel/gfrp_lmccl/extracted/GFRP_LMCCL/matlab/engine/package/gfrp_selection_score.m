function score=gfrp_selection_score(metrics,yTrain)
%GFRP_SELECTION_SCORE Prespecified v2 joint criterion, lower is better.
% Same rule for every model; no outer-test selection. Fixed 7-mode universe.
scale=max(realmin,median(double(yTrain(:))));
score=metrics.MAE/scale + 0.5*(1-metrics.MacroF1_7) + ...
    0.05*min(3,metrics.LogLoss/log(7));
end
