function prior=gfrp_probability_prior(modeIdx,groups,alpha)
%GFRP_PROBABILITY_PRIOR Positive training-only prior in configuration units.
% prior=gfrp_probability_prior(modeIdx,groups,alpha) returns 1-by-7.
% Each configuration has total weight one; its empirical within-group mode
% proportions contribute one configuration unit. alpha is a Dirichlet
% pseudocount PER MODE in configuration units (default .5).
% Empty/omitted groups treats every observation as one independent unit.
% This helper must receive TRAIN labels only, never outer-test labels.
if nargin<2,groups=[];end
if nargin<3||isempty(alpha),alpha=.5;end
if ~isnumeric(modeIdx)||~isreal(modeIdx)||~isvector(modeIdx)||isempty(modeIdx)
    error('GFRP:ProbabilityPrior:Labels','Need a nonempty numeric label vector.');
end
y=double(modeIdx(:));n=numel(y);
if any(~isfinite(y))||any(y~=floor(y))||any(y<1|y>7)
    error('GFRP:ProbabilityPrior:Labels','Training modes must be integers 1..7.');
end
if ~isnumeric(alpha)||~isreal(alpha)||~isscalar(alpha)|| ...
        ~isfinite(alpha)||alpha<=0
    error('GFRP:ProbabilityPrior:Alpha','alpha must be finite and strictly positive.');
end
if isempty(groups)
    gi=(1:n).';
else
    groups=string(groups(:));
    if numel(groups)~=n||any(ismissing(groups))||any(strlength(strtrim(groups))==0)
        error('GFRP:ProbabilityPrior:Groups','Need one nonmissing group ID per training record.');
    end
    [~,~,gi]=unique(groups);
end
ng=max(gi);
counts=accumarray(gi,1,[ng,1]);
configurationMass=accumarray(y,1./counts(gi),[7,1]);
% Scale before addition to avoid overflow for any finite alpha.
scale=max(double(ng),double(alpha));
prior=((configurationMass/scale)+(double(alpha)/scale));
prior=max(realmin,prior(:).');
prior=prior/sum(prior);
end
