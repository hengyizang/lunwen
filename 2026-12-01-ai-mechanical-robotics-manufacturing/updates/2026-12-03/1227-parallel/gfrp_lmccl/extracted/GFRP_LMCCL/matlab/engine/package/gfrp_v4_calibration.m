function cal=gfrp_v4_calibration(y,p,cls,P,groups,fold,opts)
%GFRP_V4_CALIBRATION Guarded scalar calibration from TRAINING OOF predictions.
% Every row must have been predicted by a model excluding its configuration.
% The caller generates these OOF predictions using outer-training data only.
% A SECOND group-fold crossfit fits each scalar transform without validation
% labels and gates it against identity. This is post-selection calibration:
% it does not make the upstream hyperparameter search independently nested.
% Crossfit OOF predictors can themselves share training observations: this
% gate is a training diagnostic, not independent calibration validation.
%
% Configuration-equal weights are used both to fit and to evaluate the gate.
% Temperature minimizes NLL+.005*log(T)^2 within [.5,3]. The bounded log-load
% median offset is shrunk by G/(G+20). Only accepted transforms are refitted
% on all training OOF rows. No outer-test labels are inputs to this function.
if nargin<7,opts=struct();end
opts=gfrp_v4_calibration_options(opts);
[y,p,cls,P,groups,fold]=validateInputs(y,p,cls,P,groups,fold);
n=numel(y);[~,~,gi]=unique(groups);G=max(gi);folds=unique(fold);K=numel(folds);
w=groupWeights(groups);
base=metrics(y,p,cls,P,w);
candidateP=P;candidateLoad=p;rowT=ones(n,1);rowOffset=zeros(n,1);
supported=G>=opts.minGroups&&K>=2;
supportReason='';
if ~supported
    supportReason='Insufficient configurations or calibration folds; identity retained';
else
    for j=1:K
        if numel(unique(groups(fold~=folds(j))))<opts.minTrainGroups
            supported=false;
            supportReason='A calibration-training fold has insufficient configurations; identity retained';
            break;
        end
    end
end
if supported
    for j=1:K
        tr=fold~=folds(j);va=fold==folds(j);wt=groupWeights(groups(tr));
        temp=fitTemperature(P(tr,:),cls(tr),wt,opts);
        offset=fitOffset(y(tr),p(tr),wt,numel(unique(groups(tr))),opts);
        trial=struct('temperature',temp,'loadLogOffset',offset);
        [candidateLoad(va),candidateP(va,:)]=gfrp_v4_apply_calibration(p(va),P(va,:),trial);
        rowT(va)=temp;rowOffset(va)=offset;
    end
end
candidate=metrics(y,candidateLoad,cls,candidateP,w);
% The two independent gates use only their respective task metrics.
tempAccept=supported&&(base.NLL-candidate.NLL>=opts.minNLLGain)&& ...
    (candidate.Brier-base.Brier<=opts.maxBrierIncrease);
loadAccept=supported&&(base.MAE-candidate.MAE>=opts.minLoadMAERelGain*base.MAE)&& ...
    (candidate.RMSE-base.RMSE<=opts.maxLoadRMSERelIncrease*base.RMSE);
modeReason='Crossfit NLL/Brier gate rejected temperature; identity retained';
loadReason='Crossfit MAE/RMSE gate rejected load offset; identity retained';
temperature=1;loadLogOffset=0;temperatureCandidate=1;loadOffsetCandidate=0;
if ~supported
    modeReason=supportReason;loadReason=supportReason;
else
    if tempAccept
        temperatureCandidate=fitTemperature(P,cls,w,opts);
        temperature=temperatureCandidate;
        modeReason='Accepted by training-only configuration-crossfit NLL/Brier gate';
        if temperature==1
            tempAccept=false;modeReason='Full training-OOF temperature fit retained identity';
        end
    end
    if loadAccept
        loadOffsetCandidate=fitOffset(y,p,w,G,opts);
        loadLogOffset=loadOffsetCandidate;
        loadReason='Accepted by training-only configuration-crossfit MAE/RMSE gate';
        if loadLogOffset==0
            loadAccept=false;loadReason='Full training-OOF load-offset fit retained identity';
        end
    end
end
status='IDENTITY';if tempAccept||loadAccept,status='CALIBRATED';end
if ~supported,status='INSUFFICIENT_SUPPORT';end
audit=struct('version','4.0.0','status',status,'nRecords',n, ...
    'nGroups',G,'nFolds',K,'temperatureAccepted',tempAccept, ...
    'loadAccepted',loadAccept,'temperature',temperature, ...
    'loadLogOffset',loadLogOffset,'temperatureCandidate',temperatureCandidate, ...
    'loadLogOffsetCandidate',loadOffsetCandidate, ...
    'temperatureLower',opts.temperatureBounds(1), ...
    'temperatureUpper',opts.temperatureBounds(2), ...
    'loadLogOffsetBound',log1p(opts.loadMaxFraction), ...
    'cvBaseNLL',base.NLL,'cvCandidateNLL',candidate.NLL, ...
    'cvDeltaNLL',candidate.NLL-base.NLL, ...
    'cvBaseBrier',base.Brier,'cvCandidateBrier',candidate.Brier, ...
    'cvDeltaBrier',candidate.Brier-base.Brier, ...
    'cvBaseMAE',base.MAE,'cvCandidateMAE',candidate.MAE, ...
    'cvRelativeMAEChange',(candidate.MAE-base.MAE)/max(realmin,base.MAE), ...
    'cvBaseRMSE',base.RMSE,'cvCandidateRMSE',candidate.RMSE, ...
    'cvRelativeRMSEChange',(candidate.RMSE-base.RMSE)/max(realmin,base.RMSE), ...
    'modeReason',modeReason,'loadReason',loadReason, ...
    'scope','Outer-training-only OOF; group-crossfit scalar calibration; identity fallback');
crossfit=table((1:n)',groups,fold,y,p,candidateLoad,cls,rowT,rowOffset, ...
    'VariableNames',{'row_index','cfg_id','calibration_fold','y_true', ...
    'base_load','candidate_load','mode_true','crossfit_temperature', ...
    'crossfit_load_log_offset'});
for c=1:7
    crossfit.(sprintf('base_p_mode_%d',c))=P(:,c);
    crossfit.(sprintf('candidate_p_mode_%d',c))=candidateP(:,c);
end
cal=struct('temperature',temperature,'loadLogOffset',loadLogOffset, ...
    'options',opts,'audit',audit,'crossfit',crossfit);
end

function [y,p,cls,P,groups,fold]=validateInputs(y,p,cls,P,groups,fold)
for v={y,p,cls,fold}
    q=v{1};
    if ~isnumeric(q)||~isreal(q)||~isvector(q)||isempty(q)||any(~isfinite(q(:)))
        error('GFRP:V4Calibration:Inputs','Loads, labels and folds must be nonempty finite numeric vectors.');
    end
end
y=double(y(:));p=double(p(:));cls=double(cls(:));fold=double(fold(:));n=numel(y);
if numel(p)~=n||numel(cls)~=n||numel(fold)~=n||any(y<=0)||any(p<=0)|| ...
        any(cls<1|cls>7|cls~=floor(cls))||any(fold<1|fold~=floor(fold))
    error('GFRP:V4Calibration:Inputs','Need aligned positive loads, integer modes 1:7 and positive integer folds.');
end
if ~isnumeric(P)||~isreal(P)||~ismatrix(P)||~isequal(size(P),[n,7])|| ...
        any(~isfinite(P(:)))||any(P(:)<=0)||any(abs(sum(P,2)-1)>1e-10)
    error('GFRP:V4Calibration:Probability','P must be positive, normalized and n-by-7.');
end
P=double(P);
if ~(isstring(groups)||iscellstr(groups)||isnumeric(groups))|| ...
        ~isvector(groups)||numel(groups)~=n
    error('GFRP:V4Calibration:Groups','Need one nonmissing configuration ID per row.');
end
if isnumeric(groups)&&(~isreal(groups)||any(~isfinite(groups(:))))
    error('GFRP:V4Calibration:Groups','Numeric configuration IDs must be finite and real.');
end
groups=string(groups(:));
if any(ismissing(groups))||any(strlength(strtrim(groups))==0)
    error('GFRP:V4Calibration:Groups','Configuration IDs cannot be empty or missing.');
end
[~,~,gi]=unique(groups);
if any(accumarray(gi,fold,[],@min)~=accumarray(gi,fold,[],@max))
    error('GFRP:V4Calibration:GroupLeakage','A configuration cannot cross calibration folds.');
end
end

function w=groupWeights(groups)
[~,~,g]=unique(groups);counts=accumarray(g,1);G=numel(counts);
w=1./(G*counts(g));
end

function T=fitTemperature(P,cls,w,opts)
objective=@(logT) temperatureObjective(logT,P,cls,w,opts.temperaturePenalty);
base=objective(0);T=1;
searchOptions=optimset('Display','off','TolX',1e-7,'MaxFunEvals',200);
[logT,value,exitflag]=fminbnd(objective,log(opts.temperatureBounds(1)), ...
    log(opts.temperatureBounds(2)),searchOptions);
% Explicit endpoints and exact identity prevent a bounded-search artefact
% from rejecting a boundary optimum or changing an already adequate model.
values=[base,objective(log(opts.temperatureBounds(1))), ...
    objective(log(opts.temperatureBounds(2)))];
temps=[1,opts.temperatureBounds];
if exitflag>0&&isfinite(value)
    values(end+1)=value;temps(end+1)=exp(logT);
end
[best,index]=min(values);
if best<base-1e-12,T=temps(index);end
end

function value=temperatureObjective(logT,P,cls,w,penalty)
S=log(P)/exp(logT);S=bsxfun(@minus,S,max(S,[],2));
logZ=log(sum(exp(S),2));
index=sub2ind(size(P),(1:size(P,1))',cls);
value=sum(w.*(logZ-S(index)))+penalty*logT^2;
end

function offset=fitOffset(y,p,w,G,opts)
logRatio=log(y)-log(p);[v,order]=sort(logRatio);weight=w(order);
index=find(cumsum(weight)>=0.5*sum(weight),1,'first');
bound=log1p(opts.loadMaxFraction);
offset=max(-bound,min(bound,v(index)))*(G/(G+opts.loadShrinkGroups));
end

function m=metrics(y,p,cls,P,w)
e=p-y;index=sub2ind(size(P),(1:numel(y))',cls);
target=zeros(size(P));target(index)=1;
scale=max(abs(e));rmse=0;
if scale>0,rmse=scale*sqrt(sum(w.*(e/scale).^2));end
m=struct('NLL',sum(w.*(-log(P(index)))), ...
    'Brier',sum(w.*sum((P-target).^2,2)), ...
    'MAE',sum(w.*abs(e)),'RMSE',rmse);
end
