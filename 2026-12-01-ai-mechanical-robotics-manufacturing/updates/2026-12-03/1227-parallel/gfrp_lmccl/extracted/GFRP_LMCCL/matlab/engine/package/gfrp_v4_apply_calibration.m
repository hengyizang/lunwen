function [pCal,PCal]=gfrp_v4_apply_calibration(p,P,cal)
%GFRP_V4_APPLY_CALIBRATION Apply saved scalar transforms, never refit on X.
% Inputs P are the positive normalized outputs of the common probability
% policy. Power/temperature scaling preserves their argmax. Identity returns
% exactly the supplied values; the common training-prior mix is NOT repeated.
if ~isnumeric(p)||~isreal(p)||~isvector(p)||any(~isfinite(p(:)))||any(p(:)<=0)
    if ~(isnumeric(p)&&isreal(p)&&isempty(p))
        error('GFRP:V4Apply:Load','p must contain finite positive loads.');
    end
end
pCal=double(p(:));n=numel(pCal);
if ~isnumeric(P)||~isreal(P)||~ismatrix(P)||~isequal(size(P),[n,7])|| ...
        any(~isfinite(P(:)))||any(P(:)<=0)||any(abs(sum(P,2)-1)>1e-10)
    error('GFRP:V4Apply:Probability','P must be positive, normalized and n-by-7.');
end
if ~isstruct(cal)||~isscalar(cal)||~isfield(cal,'temperature')|| ...
        ~isfield(cal,'loadLogOffset')||~isnumeric(cal.temperature)|| ...
        ~isreal(cal.temperature)||~isscalar(cal.temperature)|| ...
        ~isfinite(cal.temperature)||cal.temperature<0.5||cal.temperature>3|| ...
        ~isnumeric(cal.loadLogOffset)||~isreal(cal.loadLogOffset)|| ...
        ~isscalar(cal.loadLogOffset)||~isfinite(cal.loadLogOffset)|| ...
        abs(cal.loadLogOffset)>log1p(0.10)+1e-12
    error('GFRP:V4Apply:Calibration', ...
        'Need temperature in [0.5,3] and finite loadLogOffset bounded by log(1.10).');
end
PCal=double(P);
if cal.loadLogOffset~=0
    pCal=pCal.*exp(double(cal.loadLogOffset));
    if any(~isfinite(pCal))||any(pCal<=0)
        error('GFRP:V4Apply:NonfiniteLoad','Saved load correction produced nonfinite or nonpositive loads.');
    end
end
if cal.temperature~=1&&n>0
    score=log(PCal)/double(cal.temperature);
    score=bsxfun(@minus,score,max(score,[],2));
    PCal=max(realmin,exp(score));
    PCal=bsxfun(@rdivide,PCal,sum(PCal,2));
end
end
