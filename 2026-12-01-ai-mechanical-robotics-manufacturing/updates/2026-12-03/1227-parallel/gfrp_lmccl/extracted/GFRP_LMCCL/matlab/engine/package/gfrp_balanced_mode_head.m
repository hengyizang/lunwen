function varargout = gfrp_balanced_mode_head(action,varargin)
%GFRP_BALANCED_MODE_HEAD Toolbox-free, group/class-balanced mode learner.
% head = gfrp_balanced_mode_head('fit',raw,y,groupID,cfg)
% [prob,label] = gfrp_balanced_mode_head('predict',head,raw)
% raw is a finite numeric n-by-p PRE-TEST feature matrix. y contains 1:7.
% All scaling, class weights, priors and kernel width are fitted on TRAIN
% only. Never include outer-test rows in a fit or hyperparameter choice.
%
% cfg.method: 'softmax' (default), or 'rbf' weighted kernel-ridge scores.
% cfg.classPower: 0 (configuration-only) to 1 (full class balance), default .5.
% cfg.lambda: ridge penalty, default .02; tune only inside grouped CV.
% cfg.priorAlpha: Dirichlet pseudocount per class in configuration units (.5).
% cfg.priorMix: mixture with the training prior, default .02.
% cfg.temperature: score temperature, default 1 softmax / .25 rbf.
% cfg.kernelScale: multiple of training median nonzero distance (default 1).
% cfg.maxIter: softmax iterations, default 1200; cfg.tolerance default 1e-7.
% cfg.clip: standardized test feature clipping, default 8.
%
% These are CLASS-WEIGHTED DECISION probabilities, not calibrated posterior
% probabilities. Tempering can improve rare-class recall at the cost of
% accuracy/log-loss. An absent class receives only its declared prior-mix
% mass; no classwise generalisation can be inferred for that class.
% The objective does not use regression targets or post-test layer labels.

switch lower(char(action))
    case 'fit'
        if numel(varargin)<3
            error('GFRP:BalancedMode:Arguments','fit needs raw,y,groupID[,cfg].');
        end
        cfg=struct(); if numel(varargin)>=4, cfg=varargin{4}; end
        varargout{1}=fitHead(varargin{1},varargin{2},varargin{3},cfg);
    case 'predict'
        if numel(varargin)~=2
            error('GFRP:BalancedMode:Arguments','predict needs head,raw.');
        end
        prob=predictHead(varargin{1},varargin{2});
        varargout{1}=prob;
        if nargout>1, [~,varargout{2}]=max(prob,[],2); end
    otherwise
        error('GFRP:BalancedMode:Action','Action must be fit or predict.');
end
end

function head=fitHead(raw,y,groupID,cfg)
checkRaw(raw); raw=double(raw);
if isempty(raw) || size(raw,2)<1
    error('GFRP:BalancedMode:Empty','At least one feature and observation required.');
end
n=size(raw,1); y=double(y(:));
if numel(y)~=n || any(~isfinite(y)) || any(y~=floor(y)) || any(y<1|y>7)
    error('GFRP:BalancedMode:Label','y must contain n integers in 1:7.');
end
if ~isstruct(cfg)||~isscalar(cfg)
    error('GFRP:BalancedMode:Config','cfg must be a scalar struct.');
end
method='softmax'; if isfield(cfg,'method'),method=lower(char(cfg.method));end
if ~ismember(method,{'softmax','rbf'})
    error('GFRP:BalancedMode:Method','method must be softmax or rbf.');
end
opt=struct(); opt.method=method;
opt.classPower=option(cfg,'classPower',.5,0,1);
opt.lambda=option(cfg,'lambda',.02,1e-9,Inf);
opt.priorAlpha=option(cfg,'priorAlpha',.5,1e-9,Inf);
opt.priorMix=option(cfg,'priorMix',.02,0,1);
defaultTemp=1; if strcmp(method,'rbf'),defaultTemp=.25;end
opt.temperature=option(cfg,'temperature',defaultTemp,1e-4,Inf);
opt.kernelScale=option(cfg,'kernelScale',1,1e-4,Inf);
opt.maxIter=round(option(cfg,'maxIter',1200,1,1e6));
opt.tolerance=option(cfg,'tolerance',1e-7,1e-12,1);
opt.clip=option(cfg,'clip',8,1,1e6);

if isempty(groupID)
    gi=(1:n).';
else
    groupID=string(groupID(:));
    if numel(groupID)~=n||any(ismissing(groupID))||any(strlength(groupID)==0)
        error('GFRP:BalancedMode:Group','Need n nonmissing configuration IDs.');
    end
    [~,~,gi]=unique(groupID); % sorted only for deterministic indexing
end
ng=max(gi); counts=accumarray(gi,1,[ng,1]);
baseWeight=1./counts(gi); baseWeight=baseWeight/sum(baseWeight);
classMass=accumarray(y,baseWeight,[7,1]);
support=accumarray(y,1,[7,1]); present=find(support>0).';
classFactor=ones(7,1);
classFactor(present)=classMass(present).^(-opt.classPower);
weight=baseWeight.*classFactor(y); weight=weight/sum(weight);
prior=(ng*classMass+opt.priorAlpha)/(ng+7*opt.priorAlpha);

% Configuration-weighted scaling prevents many replicates dominating moments.
center=baseWeight.'*raw;
scale=sqrt(baseWeight.'*bsxfun(@minus,raw,center).^2);
scale(scale<1e-10)=1;
z=bsxfun(@rdivide,bsxfun(@minus,raw,center),scale);
z=max(-opt.clip,min(opt.clip,z));
K=numel(present); target=zeros(n,K);
for j=1:K,target(:,j)=double(y==present(j));end
head=struct('version','1.0.0','method',method,'options',opt,...
    'center',center,'scale',scale,'present',present,'prior',prior,...
    'n_features',size(raw,2));
head.audit=struct('n_train',n,'n_groups',ng,'class_support',support.',...
    'class_configuration_mass',ng*classMass.',...
    'class_weight_factor',classFactor.',...
    'class_total_fitting_weight',accumarray(y,weight,[7,1]).',...
    'absent_classes',find(support==0).',...
    'training_weights_sum',sum(weight),...
    'probability_note',['Class-weighted decision probabilities with explicit ',...
    'training-prior smoothing; not independently calibrated posterior probabilities.']);

if K==1
    head.constant=true;
    head.audit.iterations=0;
    return
end
head.constant=false;
if strcmp(method,'softmax')
    design=[ones(n,1),z];
    W=zeros(size(design,2),K);
    balancedPrior=weight.'*target;
    W(1,:)=log(max(balancedPrior,realmin));
    % Convex weighted multinomial loss with L2 shrinkage (no penalised bias).
    penalty=[0;ones(size(z,2),1)];
    objective=@(B) softmaxObjective(design,B,target,weight,opt.lambda,penalty);
    value=objective(W); iter=0;
    for it=1:opt.maxIter
        [~,grad]=objective(W);
        if norm(grad,'fro')<opt.tolerance,break;end
        step=1;
        accepted=false;
        for back=1:30
            candidate=W-step*grad;
            candidate=bsxfun(@minus,candidate,mean(candidate,2));
            candidateValue=objective(candidate);
            if isfinite(candidateValue)&&candidateValue<=value-1e-4*step*sum(grad(:).^2)
                accepted=true;break
            end
            step=step/2;
        end
        if ~accepted,break;end
        delta=abs(value-candidateValue);
        W=candidate;value=candidateValue;iter=it;
        if delta<=opt.tolerance*max(1,abs(value)),break;end
    end
    head.coefficients=W;
    head.audit.iterations=iter;
    head.audit.train_objective=value;
else
    dist=squaredDistances(z,z);
    nonzero=dist(triu(true(n),1)&dist>1e-12);
    if isempty(nonzero),width=1;else,width=sqrt(median(nonzero));end
    head.kernelWidth=max(1e-6,width*opt.kernelScale);
    gram=exp(-dist/(2*head.kernelWidth^2));
    intercept=weight.'*target;
    targetCenter=bsxfun(@minus,target,intercept);
    % (K + lambda*W^-1)A = centered targets is weighted kernel ridge.
    A=(gram+diag(opt.lambda./weight))\targetCenter;
    head.trainZ=z;
    head.coefficients=A;
    head.intercept=intercept;
    head.audit.iterations=1;
    head.audit.kernel_width=head.kernelWidth;
end
end

function prob=predictHead(head,raw)
checkRaw(raw);
if ~isstruct(head)||~isscalar(head)||~isfield(head,'n_features')...
        ||size(raw,2)~=head.n_features
    error('GFRP:BalancedMode:Model','Incompatible feature matrix or head.');
end
n=size(raw,1); z=bsxfun(@rdivide,bsxfun(@minus,double(raw),head.center),head.scale);
z=max(-head.options.clip,min(head.options.clip,z));
if head.constant
    conditional=ones(n,1);
elseif strcmp(head.method,'softmax')
    scores=[ones(n,1),z]*head.coefficients;
    conditional=softmax(scores/head.options.temperature);
else
    gram=exp(-squaredDistances(z,head.trainZ)/(2*head.kernelWidth^2));
    scores=bsxfun(@plus,gram*head.coefficients,head.intercept);
    conditional=softmax(scores/head.options.temperature);
end
prob=zeros(n,7);prob(:,head.present)=conditional;
prob=(1-head.options.priorMix)*prob+head.options.priorMix*repmat(head.prior.',n,1);
prob=max(realmin,prob);prob=bsxfun(@rdivide,prob,sum(prob,2));
if any(~isfinite(prob(:)))
    error('GFRP:BalancedMode:Nonfinite','Nonfinite probability detected.');
end
end

function [value,gradient]=softmaxObjective(X,W,Y,weight,lambda,penalty)
score=X*W;offset=max(score,[],2);
lse=offset+log(sum(exp(bsxfun(@minus,score,offset)),2));
perRow=lse-sum(Y.*score,2);
value=sum(weight.*perRow)+.5*lambda*sum(sum(bsxfun(@times,W.^2,penalty)));
if nargout>1
    P=softmax(score);
    gradient=X.'*bsxfun(@times,P-Y,weight)+lambda*bsxfun(@times,W,penalty);
end
end

function P=softmax(S)
S=bsxfun(@minus,S,max(S,[],2));E=exp(S);
P=bsxfun(@rdivide,E,sum(E,2));
end

function d=squaredDistances(A,B)
d=max(0,bsxfun(@plus,sum(A.^2,2),sum(B.^2,2).')-2*(A*B.'));
end

function checkRaw(raw)
if ~isnumeric(raw)||~ismatrix(raw)||~isreal(raw)||any(~isfinite(raw(:)))
    error('GFRP:BalancedMode:Input','Features must be finite real numeric matrix.');
end
end

function val=option(cfg,name,default,lo,hi)
val=default;if isfield(cfg,name),val=cfg.(name);end
if ~isnumeric(val)||~isscalar(val)||~isreal(val)||~isfinite(val)||val<lo||val>hi
    error('GFRP:BalancedMode:Option','Invalid cfg.%s.',name);
end
val=double(val);
end
