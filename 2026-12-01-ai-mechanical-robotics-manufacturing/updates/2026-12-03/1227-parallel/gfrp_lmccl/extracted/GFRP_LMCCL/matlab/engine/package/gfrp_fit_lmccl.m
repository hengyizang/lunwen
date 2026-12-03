function model = gfrp_fit_lmccl(X, yLoad, modeIdx, cfg)
%GFRP_FIT_LMCCL Fit the layer-aware mechanism-competing joint predictor.
%   model = gfrp_fit_lmccl(X, yLoad, modeIdx, cfg)
%   X is the frozen X_inputs table (record_id is ignored). yLoad is kN;
%   modeIdx contains integers 1,...,7. Only base MATLAB is required.
%
%   Optional cfg: group_id (configuration identifiers, for equal group
%   weighting and repeatability noise), lambdaPhysics, lambdaResidual,
%   lambdaMode, t0_mm (Inf means linear GFS thickness),
%   maxCorrectionFraction, disableResidual, maxFunEvals, maxModeIter.
%   Every cfg is training-only. Never pass held-out labels into cfg.
%
%   Outputs are EFFECTIVE mechanical proxies. Coupon strengths, hole
%   diameters and progressive damage were not measured in X; fitted branch
%   parameters must not be interpreted as material strengths or a PINN.

if nargin < 4 || isempty(cfg)
    cfg = struct();
end
if ~isstruct(cfg) || ~isscalar(cfg)
    error('LMCCL:Config', 'cfg must be a scalar struct.');
end
f = gfrp_lmccl_features(X);
n = numel(f.tp);
y = double(yLoad(:));
modeIdx = double(modeIdx(:));
if numel(y) ~= n || any(~isfinite(y)) || any(y <= 0)
    error('LMCCL:Load', 'yLoad requires one finite positive kN value per X row.');
end
if numel(modeIdx) ~= n || any(~isfinite(modeIdx)) ...
        || any(modeIdx ~= floor(modeIdx)) || any(modeIdx < 1 | modeIdx > 7)
    error('LMCCL:Mode', 'modeIdx must contain exactly integers 1 through 7.');
end
opt.lambdaPhysics = getOption(cfg,'lambdaPhysics',0.035,0,Inf);
opt.lambdaResidual = getOption(cfg,'lambdaResidual',0.025,0,Inf);
opt.lambdaMode = getOption(cfg,'lambdaMode',0.05,0,Inf);
opt.t0_mm = getOption(cfg,'t0_mm',Inf,realmin,Inf);
opt.maxCorrectionFraction = getOption(cfg,'maxCorrectionFraction',0.30,0,1);
opt.maxFunEvals = round(getOption(cfg,'maxFunEvals',2600,100,Inf));
opt.physicsRestarts = round(getOption(cfg,'physicsRestarts',1,1,12));
opt.maxModeIter = round(getOption(cfg,'maxModeIter',1200,30,Inf));
opt.softminPower = 24;
opt.studentNu = 4;
opt.disableResidual = false;
if isfield(cfg,'disableResidual')
    if ~isscalar(cfg.disableResidual) || ...
            ~(islogical(cfg.disableResidual) || isnumeric(cfg.disableResidual)) ...
            || ~ismember(double(cfg.disableResidual),[0,1])
        error('LMCCL:DisableResidual', 'disableResidual must be scalar logical.');
    end
    opt.disableResidual = logical(cfg.disableResidual);
end

group = [];
if isfield(cfg,'group_id')
    group = string(cfg.group_id(:));
elseif isfield(cfg,'groupID')
    group = string(cfg.groupID(:));
end
if isempty(group)
    obsWeight = ones(n,1)/n;
    groupIndex = (1:n).';
    nGroup = n;
else
    if numel(group) ~= n || any(ismissing(group))
        error('LMCCL:Groups', 'group_id requires one nonmissing ID per X row.');
    end
    [~,~,groupIndex] = unique(group,'stable');
    nGroup = max(groupIndex);
    groupSize = accumarray(groupIndex,1,[nGroup,1]);
    obsWeight = 1 ./ groupSize(groupIndex) / nGroup;
end

% Pooled within-configuration replicate noise is estimated only on train.
sigma = 0.065;
if ~isempty(group)
    within = zeros(n,1);
    logy = log(y);
    for j = 1:nGroup
        ix = groupIndex == j;
        within(ix) = logy(ix) - median(logy(ix));
    end
    sigma = min(0.25,max(0.025,1.4826*median(abs(within))));
end
if isfield(cfg,'studentScale')
    sigma = getOption(cfg,'studentScale',sigma,0.005,1);
end

% Data-informed, regularized initialization; no coupon strength is implied.
uInit = initialPhysics(f,y,opt.t0_mm);
o = optimset('Display','off','MaxFunEvals',opt.maxFunEvals, ...
    'MaxIter',opt.maxFunEvals,'TolX',1e-5,'TolFun',1e-7);
physicsLoss = @(u) studentLoss(log(y), ...
    gfrp_lmccl_capacities_log(u,f,opt.t0_mm,opt.softminPower), ...
    sigma,opt.studentNu,obsWeight) + opt.lambdaPhysics * ...
    (mean((u(1:9)-uInit(1:9)).^2) + 2*mean(u(10:11).^2));
uBest=uInit; physObjective=physicsLoss(uInit); physicsExit=-2;
restartAudit=zeros(opt.physicsRestarts,4);
for start=1:opt.physicsRestarts
    uStart=uInit;
    if start>1
        % Deterministic dispersed starts; never inspect validation labels.
        uStart=uInit + 0.25*sin((1:11)'*(start-1)*1.61803398875);
    end
    [uTry,costTry,exitTry,solverOutput]=fminsearch(physicsLoss,uStart,o);
    restartAudit(start,:)=[start,costTry,exitTry,solverOutput.funcCount];
    if isfinite(costTry) && (costTry<physObjective || ...
            (abs(costTry-physObjective)<1e-10 && exitTry>physicsExit))
        uBest=uTry; physObjective=costTry; physicsExit=exitTry;
    end
end
if ~isfinite(physObjective) || physObjective > physicsLoss(uInit)
    uBest = uInit;
    physObjective = physicsLoss(uInit);
    physicsExit = -2;
end
[C,logP0,effective] = gfrp_lmccl_capacities(uBest,f,opt.t0_mm,opt.softminPower);

% A small bounded correction can absorb effects absent from the area proxy.
% Center and scale using training predictors only, also when disabled.
[resZ,centerRes,scaleRes] = standardizeTraining(f.residualRaw);
resZ = [ones(n,1),resZ];
rho = log1p(opt.maxCorrectionFraction);
theta = zeros(size(resZ,2),1);
residualExit = 0;
if ~opt.disableResidual && rho > 0
    target = (log(y)-logP0)/rho;
    target = atanh(min(0.9,max(-0.9,target)));
    penalty = diag([0.002, repmat(max(0.001,opt.lambdaResidual),1,size(resZ,2)-1)]);
    theta0 = (resZ' * bsxfun(@times,resZ,obsWeight) + penalty) \ ...
        (resZ' * (obsWeight .* target));
    theta0 = min(3,max(-3,theta0));
    residualLoss = @(b) studentLoss(log(y), ...
        logP0 + rho*tanh(resZ*b),sigma,opt.studentNu,obsWeight) ...
        + opt.lambdaResidual*mean(b(2:end).^2) + 0.001*b(1)^2;
    [theta,cost,residualExit] = fminsearch(residualLoss,theta0,o);
    if ~isfinite(cost) || cost > residualLoss(zeros(size(theta0)))
        theta = zeros(size(theta0));
        residualExit = -2;
    end
end
logYhat = logP0 + rho*tanh(resZ*theta);

% Seven-class probability head uses ONLY input geometry and learned
% mechanical margins. It does not use observed mode or post-test layer modes
% at prediction time. Mode 5 may be absent from grouped training folds.
modalRaw = makeModalRaw(f,C,logP0);
[modalZ,centerModal,scaleModal] = standardizeTraining(modalRaw);
modalZ = [ones(n,1),modalZ];
support = accumarray(modeIdx,1,[7,1]);
prior = (support + 0.5) / (n + 3.5);
[W,fitModeLoss,modeIterations] = fitSoftmax(modalZ,modeIdx,obsWeight, ...
    prior,opt.lambdaMode,opt.maxModeIter);

model = struct();
model.model_name = 'LMCCL shared-capacity dual-output predictor';
model.version = '1.0.0';
model.mechanism_order = {'Bearing','Shear_out','Net_tension'};
model.class_labels = arrayfun(@(k)sprintf('Mode %d',k),1:7,'UniformOutput',false);
model.options = opt;
model.params = struct();
model.params.physics_unconstrained = uBest(:);
model.params.base_strength_effective_MPa = effective.base_MPa;
model.params.base_strength_grade_order = {'C100B','C150'};
model.params.gfs_strength_effective_MPa = effective.gfs_MPa;
model.params.gfs_family_factor_0_90_CSM_pm45 = effective.family_factor_0_90_CSM_pm45;
model.params.t0_mm = opt.t0_mm;
model.params.softmin_power = opt.softminPower;
model.params.max_log_correction = rho;
model.params.residual_coef = theta(:);
model.params.mode_coef = W;
model.preprocessing = struct('residual_center',centerRes, ...
    'residual_scale',scaleRes,'modal_center',centerModal, ...
    'modal_scale',scaleModal,'residual_feature_names',{f.residualNames}, ...
    'modal_feature_names',{{'log_B_over_S','log_B_over_N', ...
    'e_over_d','w_over_d','log1p_gfs_to_plate','is_C150', ...
    'fraction_CSM','fraction_pm45','log_d_over_16','log_P0'}});
model.audit = struct();
model.audit.n_records = n;
model.audit.n_configuration_groups = nGroup;
model.audit.mode_support_1_to_7 = support(:).';
model.audit.unseen_training_modes = find(support==0).';
model.audit.grade_support_C100B_C150 = [sum(f.gradeIndex==1),sum(f.gradeIndex==2)];
model.audit.physics_solver_exitflag = physicsExit;
model.audit.physics_restart_audit_start_loss_exit_nfeval=restartAudit;
model.audit.residual_solver_exitflag = residualExit;
model.audit.mode_iterations = modeIterations;
model.audit.physics_objective = physObjective;
model.audit.mode_train_logloss_smoothed = fitModeLoss;
model.audit.pooled_log_repeat_scale = sigma;
model.audit.train_MAE_kN_optimistic = sum(obsWeight .* abs(y-exp(logYhat)));
model.audit.train_RMSE_kN_optimistic = sqrt(sum(obsWeight .* (y-exp(logYhat)).^2));
model.audit.capacity_proxy_note = [ ...
    'A_S uses e-d/2 and A_N uses w-d; hole diameter and coupon ', ...
    'strength are unavailable. Strengths are effective fitted coefficients.'];
model.audit.mode_probability_note = [ ...
    'Softmax probabilities are NOT externally calibrated; modes missing ', ...
    'from a training split cannot have a validated classwise recall.'];
end

function value = getOption(cfg,name,default,minimum,maximum)
value = default;
if isfield(cfg,name)
    value = cfg.(name);
end
if ~isnumeric(value) || ~isscalar(value) || ~isreal(value) || isnan(value) ...
        || value < minimum || value > maximum
    error('LMCCL:Option', 'Invalid cfg.%s.',name);
end
value = double(value);
end

function u = initialPhysics(f,y,t0)
n = numel(y);
g = zeros(3,2);
control = f.t_gfs_mm == 0;
for m = 1:3
    raw = 1000*y ./ (f.area(:,m).*f.tp);
    pooled = raw(control);
    if isempty(pooled), pooled = raw; end
    for grade = 1:2
        ix = control & f.gradeIndex == grade;
        if any(ix)
            g(m,grade) = median(raw(ix));
        else
            g(m,grade) = median(pooled);
        end
    end
end
g = min(450,max(5,g));
if isinf(t0)
    tEff = f.t_gfs_mm;
else
    tEff = t0*(-expm1(-f.t_gfs_mm/t0));
end
r = zeros(3,1);
for m = 1:3
    base = g(m,f.gradeIndex).';
    raw = (1000*y./f.area(:,m)-f.tp.*base) ./ max(0.1,tEff);
    keep = f.t_gfs_mm>0 & raw>5 & isfinite(raw);
    fallback = [200;60;80];
    if any(keep)
        r(m) = min(500,max(10,median(raw(keep))));
    else
        r(m) = fallback(m);
    end
end
u = [log(g(:));log(r(:));0;0];
assert(numel(u)==11 && n>0);
end

function val = studentLoss(logY,logMu,s,nu,weights)
r = (logY-logMu)/s;
val = sum(weights .* (((nu+1)/2)*log1p((r.^2)/nu)));
end

function [z,center,scale] = standardizeTraining(raw)
center = mean(raw,1);
scale = std(raw,0,1);
scale(scale < 0.25) = 1;
z = bsxfun(@rdivide,bsxfun(@minus,raw,center),scale);
z = min(8,max(-8,z));
end

function raw = makeModalRaw(f,C,logP0)
raw = [log(C(:,1)./C(:,2)),log(C(:,1)./C(:,3)), ...
    f.residualRaw, logP0];
end

function [W,objective,it] = fitSoftmax(Z,cls,weight,prior,lambda,maxIter)
[n,p] = size(Z);
K = 7;
W = zeros(p,K);
W(1,:) = log(prior(:)).';
Y = full(sparse((1:n).',cls,ones(n,1),n,K));
epsSmooth = 0.03;
Y = (1-epsSmooth)*Y + epsSmooth*repmat(prior(:).',n,1);
m = zeros(p,K); v = zeros(p,K);
rate = 0.04;
for it = 1:maxIter
    P = stableSoftmax(Z*W);
    G = Z' * bsxfun(@times,P-Y,weight);
    G(2:end,:) = G(2:end,:) + lambda*W(2:end,:);
    m = 0.9*m + 0.1*G;
    v = 0.999*v + 0.001*G.^2;
    mHat = m/(1-0.9^it);
    vHat = v/(1-0.999^it);
    W = W-rate*mHat./(sqrt(vHat)+1e-8);
    if it>100 && max(abs(G(:))) < 2e-5
        break;
    end
end
P = stableSoftmax(Z*W);
objective = -sum(weight .* sum(Y.*log(max(P,realmin)),2)) ...
    + lambda/2*sum(sum(W(2:end,:).^2));
end

function P = stableSoftmax(score)
score = bsxfun(@minus,score,max(score,[],2));
e = exp(score);
P = bsxfun(@rdivide,e,sum(e,2));
end
