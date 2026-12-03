function P=gfrp_probability_policy(Praw,prior,mix)
%GFRP_PROBABILITY_POLICY Same final positive prior mixture for all families.
% P=gfrp_probability_policy(Praw,prior,mix) normalises a finite nonnegative
% n-by-7 matrix and mixes it with a TRAIN-only positive 1-by-7 prior.
% Default mix=.02. A zero raw row falls back to prior, independently of
% other prediction rows. mix must be >0 to ensure positive absent-class mass.
% This is a common probability-floor convention, NOT posterior calibration.
% Different intrinsic classifier smoothing can still differ across families.
if nargin<3||isempty(mix),mix=.02;end
if ~isnumeric(Praw)||~isreal(Praw)||~ismatrix(Praw)||size(Praw,2)~=7|| ...
        any(~isfinite(Praw(:)))||any(Praw(:)<0)
    error('GFRP:ProbabilityPolicy:Raw','Praw must be finite, nonnegative and n-by-7.');
end
if ~isnumeric(prior)||~isreal(prior)||~isvector(prior)||numel(prior)~=7|| ...
        any(~isfinite(prior(:)))||any(prior(:)<=0)
    error('GFRP:ProbabilityPolicy:Prior','Need a finite strictly positive seven-mode training prior.');
end
if ~isnumeric(mix)||~isreal(mix)||~isscalar(mix)||~isfinite(mix)||mix<=0||mix>1
    error('GFRP:ProbabilityPolicy:Mix','mix must be in (0,1].');
end
prior=double(prior(:).');prior=prior/max(prior);prior=prior/sum(prior);
P=double(Praw);n=size(P,1);
if n==0,return;end
rowMax=max(P,[],2);nonzero=rowMax>0;
P(nonzero,:)=bsxfun(@rdivide,P(nonzero,:),rowMax(nonzero));
if any(nonzero)
    P(nonzero,:)=bsxfun(@rdivide,P(nonzero,:),sum(P(nonzero,:),2));
end
if any(~nonzero),P(~nonzero,:)=repmat(prior,sum(~nonzero),1);end
P=(1-double(mix))*P+double(mix)*repmat(prior,n,1);
P=max(realmin,P);P=bsxfun(@rdivide,P,sum(P,2));
end
