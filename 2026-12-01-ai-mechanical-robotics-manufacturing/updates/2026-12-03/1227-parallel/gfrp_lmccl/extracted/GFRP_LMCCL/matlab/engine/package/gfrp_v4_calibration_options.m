function opts=gfrp_v4_calibration_options(overrides)
%GFRP_V4_CALIBRATION_OPTIONS Prespecified, label-free v4 calibration controls.
% The same defaults apply to every model family. These values must not be
% selected after inspecting an outer-test score. Unknown controls are errors.
opts=struct('temperatureBounds',[0.5,3], ...
    'temperaturePenalty',0.005,'minNLLGain',0.002, ...
    'maxBrierIncrease',0.002,'loadMaxFraction',0.10, ...
    'loadShrinkGroups',20,'minLoadMAERelGain',0.005, ...
    'maxLoadRMSERelIncrease',0.005,'minGroups',6,'minTrainGroups',3);
if nargin<1||isempty(overrides),return;end
if ~isstruct(overrides)||~isscalar(overrides)
    error('GFRP:V4Calibration:Options','Calibration options must be one scalar structure.');
end
names=fieldnames(overrides);allowed=fieldnames(opts);
for j=1:numel(names)
    if ~ismember(names{j},allowed)
        error('GFRP:V4Calibration:UnknownOption','Unknown calibration option: %s.',names{j});
    end
    opts.(names{j})=overrides.(names{j});
end
b=opts.temperatureBounds;
if ~isnumeric(b)||~isreal(b)||~isvector(b)||numel(b)~=2|| ...
        any(~isfinite(b))||b(1)<0.5||b(2)>3||b(2)<=b(1)||b(1)>1||b(2)<1
    error('GFRP:V4Calibration:TemperatureBounds', ...
        'temperatureBounds must increase within [0.5,3] and contain 1.');
end
opts.temperatureBounds=double(b(:).');
nonnegative={'temperaturePenalty','minNLLGain','maxBrierIncrease', ...
    'loadShrinkGroups','minLoadMAERelGain','maxLoadRMSERelIncrease'};
for j=1:numel(nonnegative)
    v=opts.(nonnegative{j});
    if ~isnumeric(v)||~isreal(v)||~isscalar(v)||~isfinite(v)||v<0
        error('GFRP:V4Calibration:OptionValue','%s must be finite, scalar and nonnegative.',nonnegative{j});
    end
    opts.(nonnegative{j})=double(v);
end
v=opts.loadMaxFraction;
if ~isnumeric(v)||~isreal(v)||~isscalar(v)||~isfinite(v)||v<0||v>0.10
    error('GFRP:V4Calibration:OptionValue','loadMaxFraction must be in [0,0.10].');
end
opts.loadMaxFraction=double(v);
for key={'minGroups','minTrainGroups'}
    v=opts.(key{1});
    if ~isnumeric(v)||~isreal(v)||~isscalar(v)||~isfinite(v)||v<2||v~=floor(v)
        error('GFRP:V4Calibration:OptionValue','%s must be an integer >=2.',key{1});
    end
    opts.(key{1})=double(v);
end
end
