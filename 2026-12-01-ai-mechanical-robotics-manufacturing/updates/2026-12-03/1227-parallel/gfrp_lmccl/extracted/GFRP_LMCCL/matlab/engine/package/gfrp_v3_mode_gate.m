function [eligible,detail]=gfrp_v3_mode_gate(candidate,reference,gate)
%GFRP_V3_MODE_GATE Conservative INNER-OOF-only mode-head admission rule.
% This rule prevents forcing a new classifier merely because it was added.
% It is NOT a guarantee about a future outer-test partition. Metrics must
% be computed from the same inner out-of-fold observations for each head.
% Legacy candidates are handled by the caller as always eligible.
if nargin<3||isempty(gate),gate=struct();end
if ~isstruct(gate)||~isscalar(gate)
    error('GFRP:V3Gate:Options','gate must be a scalar structure.');
end
opts=struct('minF1Gain',.01,'maxAccuracyDrop',.005, ...
    'maxBrierIncrease',.01,'maxLogLossIncrease',.05);
names=fieldnames(opts);
for j=1:numel(names)
    if isfield(gate,names{j}),opts.(names{j})=gate.(names{j});end
    value=opts.(names{j});
    if ~isnumeric(value)||~isreal(value)||~isscalar(value)|| ...
            ~isfinite(value)||value<0
        error('GFRP:V3Gate:Options','Invalid gate.%s.',names{j});
    end
end
required={'MacroF1_7','Accuracy','Brier','LogLoss'};
for j=1:numel(required)
    key=required{j};
    checkMetric(candidate,key);checkMetric(reference,key);
end
detail=struct();
detail.options=opts;
detail.F1Gain=double(candidate.MacroF1_7)-double(reference.MacroF1_7);
detail.AccuracyDelta=double(candidate.Accuracy)-double(reference.Accuracy);
detail.BrierDelta=double(candidate.Brier)-double(reference.Brier);
detail.LogLossDelta=double(candidate.LogLoss)-double(reference.LogLoss);
detail.F1Pass=detail.F1Gain>=opts.minF1Gain-1e-12;
detail.AccuracyPass=detail.AccuracyDelta>=-opts.maxAccuracyDrop-1e-12;
detail.BrierPass=detail.BrierDelta<=opts.maxBrierIncrease+1e-12;
detail.LogLossPass=detail.LogLossDelta<=opts.maxLogLossIncrease+1e-12;
eligible=detail.F1Pass&&detail.AccuracyPass&&detail.BrierPass&&detail.LogLossPass;
detail.Eligible=eligible;
detail.scope='Same-partition inner OOF only; no outer labels used';
if eligible
    detail.reason='All inner-OOF safeguards passed';
else
    labels={'F1 gain','Accuracy','Brier','LogLoss'};
    failed=~[detail.F1Pass,detail.AccuracyPass,detail.BrierPass,detail.LogLossPass];
    detail.reason=['Rejected: ' strjoin(labels(failed),', ')];
end
end

function checkMetric(metrics,key)
if istable(metrics)
    present=height(metrics)==1&&ismember(key,metrics.Properties.VariableNames);
elseif isstruct(metrics)
    present=isscalar(metrics)&&isfield(metrics,key);
else
    present=false;
end
if ~present
    error('GFRP:V3Gate:Metrics','Need one-row/struct metrics with %s.',key);
end
value=metrics.(key);
if ~isnumeric(value)||~isreal(value)||~isscalar(value)||~isfinite(value)
    error('GFRP:V3Gate:Metrics','Metric %s must be finite scalar.',key);
end
end
