function model = gfrp_fit_baseline(family, X, yLoad, modeIdx, cfg)
%GFRP_FIT_BASELINE Fit a leakage-safe, independent comparator.
%   MODEL = GFRP_FIT_BASELINE(FAMILY,X,YLOAD,MODEIDX,CFG) accepts an X_inputs
%   table, failure loads in kN, and integer mode indices 1,...,7. FAMILY is
%   'MeanPrior', 'Ridge', 'KernelRBF', 'KNN', or the optional toolbox
%   families 'RandomForest', 'SVM_ECOC', 'GaussianProcess_ECOC' and
%   'BoostedTrees'.
%   The first four families need only base MATLAB (R2020a or newer).
%   The optional families use Statistics and Machine Learning Toolbox.
%
%   Relevant CFG fields: lambda (Ridge regularization, default 10; kernel
%   regularization, default 0.5), bandwidth (RBF distance scale; estimated
%   from TRAIN distances if absent), k (KNN neighbors, default 7), nTrees
%   (RandomForest trees, default 200). The base probability heads are
%   distinct: empirical prior, regularized multinomial softmax, RBF kernel
%   smoothing, and inverse-distance KNN. Optional RandomForest fits a
%   separate classification forest. Each probability head uses only train.
%   No IDs, campaign labels, load, or failure annotations become features.

if nargin < 5 || isempty(cfg)
    cfg = struct();
end
if ~isstruct(cfg) || ~isscalar(cfg)
    error('GFRP:Baseline:Config', 'cfg must be a scalar struct.');
end
if ~(ischar(family) || (isstring(family) && isscalar(family)))
    error('GFRP:Baseline:Family', 'family must be a scalar text value.');
end
family = char(string(family));
choices = {'MeanPrior','Ridge','KernelRBF','KNN','RandomForest', ...
    'SVM_ECOC','GaussianProcess_ECOC','BoostedTrees'};
if ~any(strcmp(family,choices))
    error('GFRP:Baseline:Family', 'Unknown baseline family: %s.',family);
end
if ~istable(X)
    error('GFRP:Baseline:Inputs', 'X must be an input table.');
end
n = height(X);
if n < 1 || ~isnumeric(yLoad) || ~isreal(yLoad) || numel(yLoad) ~= n || ...
        any(~isfinite(yLoad(:))) || any(yLoad(:) <= 0)
    error('GFRP:Baseline:Load', ...
        'yLoad must have one finite, positive number per row of X.');
end
if ~isnumeric(modeIdx) || ~isreal(modeIdx) || numel(modeIdx) ~= n || ...
        any(~isfinite(modeIdx(:))) || any(modeIdx(:) < 1) || ...
        any(modeIdx(:) > 7) || any(modeIdx(:) ~= round(modeIdx(:)))
    error('GFRP:Baseline:Mode', ...
        'modeIdx must contain integer class indices 1 through 7.');
end
% Store targets as columns: KNN and accumarray expect one scalar per neighbor.
yLoad = double(yLoad(:));
modeIdx = double(modeIdx(:));

[raw, numNames] = localNumericalFeatures(X);
grade = localLabels(X,'pgfrp_grade');
stack = localLabels(X,'gfs_stack_code');
feature = struct();
feature.numericNames = numNames;
feature.numericMean = mean(raw,1);
feature.numericScale = std(raw,0,1);
feature.numericScale(feature.numericScale < 1e-12) = 1;
feature.gradeLevels = unique(grade,'stable');
feature.gfsLevels = unique(stack,'stable');
numericZ = bsxfun(@rdivide,bsxfun(@minus,raw,feature.numericMean), ...
    feature.numericScale);
gradeZ = localOneHot(grade,feature.gradeLevels);
stackZ = localOneHot(stack,feature.gfsLevels);
Z = [numericZ gradeZ stackZ];

model = struct();
model.family = family;
model.version = 'baseline-1.1.0-2026-09-27';
model.feature = feature;
model.classNames = arrayfun(@(j) sprintf('Mode %d',j),1:7, ...
    'UniformOutput',false);
model.modeCounts = accumarray(modeIdx,1,[7 1])';
model.modePrior = model.modeCounts / n;
model.meanLoad = mean(yLoad);
model.params = struct();

% Only model-training rows are stored. At prediction time, these support
% the nonparametric probability heads and the KNN regression baseline.
model.trainZ = Z;
model.trainModes = modeIdx;
model.modeHead = struct();

switch family
    case 'MeanPrior'
        % Same mean and empirical seven-class prior for all observations.
        model.modeHead.type = 'Prior';
    case 'Ridge'
        lambda = localPositiveScalar(cfg,'lambda',10);
        A = [ones(n,1) Z];
        P = diag([0 ones(1,size(Z,2))]);
        model.coefficients = (A'*A + lambda*P) \ (A'*yLoad);
        model.params.lambda = lambda;
        % Penalized multinomial cross-entropy, trained with fixed-step
        % first-order optimization; no Statistics Toolbox dependency.
        active = find(model.modeCounts > 0);
        model.modeHead.type = 'Softmax';
        model.modeHead.activeClasses = active;
        modeLambda = localPositiveScalar(cfg,'modeLambda',0.03);
        maxIter = localPositiveInteger(cfg,'modeMaxIter',800);
        model.params.modeLambda = modeLambda;
        model.params.modeMaxIter = maxIter;
        if numel(active) == 1
            model.modeHead.coefficients = zeros(size(A,2),1);
            model.modeHead.iterations = 0;
        else
            [modeCoef,iterations] = localFitSoftmax(A,modeIdx,active, ...
                modeLambda,maxIter);
            model.modeHead.coefficients = modeCoef;
            model.modeHead.iterations = iterations;
        end
    case 'KernelRBF'
        lambda = localPositiveScalar(cfg,'lambda',0.5);
        D2 = localSquaredDistances(Z,Z);
        if isfield(cfg,'bandwidth') && ~isempty(cfg.bandwidth)
            bandwidth = localPositiveScalar(cfg,'bandwidth',1);
        else
            tri = triu(true(n),1);
            positive = D2(tri & D2 > 1e-12);
            if isempty(positive)
                bandwidth = 1;
            else
                bandwidth = sqrt(median(positive));
            end
        end
        K = exp(-D2/(2*bandwidth^2));
        model.dualCoefficients = (K + lambda*eye(n)) \ ...
            (yLoad-model.meanLoad);
        model.params.lambda = lambda;
        model.params.bandwidth = bandwidth;
        model.modeHead.type = 'KernelRBF';
        model.modeHead.trainingIndicators = full(sparse((1:n)', ...
            modeIdx,1,n,7));
        model.params.modePriorWeight = localNonnegativeScalar(cfg, ...
            'modePriorWeight',0.2);
    case 'KNN'
        model.trainLoads = yLoad;
        model.params.k = localPositiveInteger(cfg,'k',7);
        model.params.distancePower = localPositiveScalar(cfg, ...
            'distancePower',2);
        model.modeHead.type = 'KNN';
        model.params.modeK = localPositiveInteger(cfg,'modeK',7);
        model.params.modePower = localPositiveScalar(cfg,'modePower',2);
        model.params.modePriorWeight = localNonnegativeScalar(cfg, ...
            'modePriorWeight',0.2);
    case 'RandomForest'
        localRequireToolbox({'TreeBagger'},family);
        nTrees = localPositiveInteger(cfg,'nTrees',200);
        minLeafSize = localPositiveInteger(cfg,'minLeafSize',3);
        seed = localNonnegativeInteger(cfg,'seed',17);
        previous = rng;
        restoreRng = onCleanup(@() rng(previous)); %#ok<NASGU>
        rng(seed,'twister');
        model.forest = TreeBagger(nTrees,Z,yLoad, ...
            'Method','regression','MinLeafSize',minLeafSize, ...
            'NumPredictorsToSample',max(1,round(sqrt(size(Z,2)))));
        model.params.nTrees = nTrees;
        model.params.minLeafSize = minLeafSize;
        model.params.seed = seed;
        if numel(find(model.modeCounts>0)) == 1
            model.modeHead.type = 'Prior';
        else
            model.modeHead.type = 'RandomForest';
            model.modeHead.forest = TreeBagger(nTrees,Z,modeIdx, ...
                'Method','classification','MinLeafSize',minLeafSize, ...
                'NumPredictorsToSample', ...
                max(1,round(sqrt(size(Z,2)))));
        end
        model.params.modePriorWeight = localNonnegativeScalar(cfg, ...
            'modePriorWeight',0.2);
    case 'SVM_ECOC'
        localRequireToolbox({'fitrsvm','fitcecoc','templateSVM'},family);
        seed = localNonnegativeInteger(cfg,'seed',20260927);
        previous = rng;
        restoreRng = onCleanup(@() rng(previous)); %#ok<NASGU>
        rng(seed,'twister');
        responseScale = localResponseScale(yLoad);
        kernelScale = localPositiveScalar(cfg,'kernelScale',1);
        boxFactor = localPositiveScalar(cfg,'boxConstraintFactor',1);
        epsilonFraction = localPositiveScalar(cfg,'epsilonFraction',0.05);
        boxConstraint = boxFactor*responseScale;
        epsilon = epsilonFraction*responseScale;
        model.regressor = fitrsvm(Z,yLoad, ...
            'KernelFunction','gaussian','KernelScale',kernelScale, ...
            'BoxConstraint',boxConstraint,'Epsilon',epsilon, ...
            'Standardize',false);
        model.params.kernelScale = kernelScale;
        model.params.boxConstraintFactor = boxFactor;
        model.params.boxConstraint = boxConstraint;
        model.params.epsilonFraction = epsilonFraction;
        model.params.epsilon = epsilon;
        model.params.seed = seed;
        [model.modeHead,modeParams] = localFitECOCSVM( ...
            Z,modeIdx,model.modeCounts,cfg);
        model.params = localMergeStruct(model.params,modeParams);
    case 'GaussianProcess_ECOC'
        localRequireToolbox({'fitrgp','fitcecoc','templateSVM'},family);
        seed = localNonnegativeInteger(cfg,'seed',20260927);
        previous = rng;
        restoreRng = onCleanup(@() rng(previous)); %#ok<NASGU>
        rng(seed,'twister');
        responseScale = localResponseScale(yLoad);
        noiseFraction = localPositiveScalar(cfg,'noiseFraction',0.05);
        noiseSigma = noiseFraction*responseScale;
        model.regressor = fitrgp(Z,yLoad, ...
            'KernelFunction','squaredexponential', ...
            'BasisFunction','constant','FitMethod','exact', ...
            'PredictMethod','exact','Standardize',false, ...
            'Sigma',noiseSigma,'ConstantSigma',true);
        model.params.kernelFunction = 'squaredexponential';
        model.params.noiseFraction = noiseFraction;
        model.params.noiseSigma = noiseSigma;
        model.params.seed = seed;
        [model.modeHead,modeParams] = localFitECOCSVM( ...
            Z,modeIdx,model.modeCounts,cfg);
        model.params = localMergeStruct(model.params,modeParams);
    case 'BoostedTrees'
        localRequireToolbox({'fitrensemble','fitcensemble','templateTree'},family);
        nCycles = localPositiveInteger(cfg,'nCycles',150);
        learnRate = localPositiveScalar(cfg,'learnRate',0.05);
        minLeafSize = localPositiveInteger(cfg,'minLeafSize',3);
        maxNumSplits = localPositiveInteger(cfg,'maxNumSplits',20);
        seed = localNonnegativeInteger(cfg,'seed',20260927);
        previous = rng;
        restoreRng = onCleanup(@() rng(previous)); %#ok<NASGU>
        rng(seed,'twister');
        tree = templateTree('MinLeafSize',minLeafSize, ...
            'MaxNumSplits',maxNumSplits);
        model.regressor = fitrensemble(Z,yLoad,'Method','LSBoost', ...
            'NumLearningCycles',nCycles,'LearnRate',learnRate, ...
            'Learners',tree);
        model.params.nCycles = nCycles;
        model.params.learnRate = learnRate;
        model.params.minLeafSize = minLeafSize;
        model.params.maxNumSplits = maxNumSplits;
        model.params.seed = seed;
        active = find(model.modeCounts>0);
        model.modeHead.activeClasses = active;
        if numel(active)==1
            model.modeHead.type = 'Prior';
            model.params.modeMethod = 'Prior';
            model.params.modeProbabilityMethod = 'Prior';
        else
            if numel(active)==2
                requestedMethod = 'AdaBoostM1';
            else
                requestedMethod = 'AdaBoostM2';
            end
            model.modeHead.type = 'BoostedTrees';
            try
                if numel(active)==2
                    model.modeHead.classifier = fitcensemble(Z,modeIdx, ...
                        'Method',requestedMethod, ...
                        'NumLearningCycles',nCycles, ...
                        'LearnRate',learnRate,'Learners',tree, ...
                        'ClassNames',active(:), ...
                        'ScoreTransform','doublelogit');
                    probabilityMethod = 'DoubleLogitPosterior';
                else
                    model.modeHead.classifier = fitcensemble(Z,modeIdx, ...
                        'Method',requestedMethod, ...
                        'NumLearningCycles',nCycles, ...
                        'LearnRate',learnRate,'Learners',tree, ...
                        'ClassNames',active(:));
                    probabilityMethod = 'Softmax_AdaBoostM2Scores';
                end
                usedMethod = requestedMethod;
            catch boostException
                % Very rare classes in a grouped training fold can make an
                % AdaBoost weak learner degenerate.  Bagged trees preserve
                % the same leakage-safe train partition and class mapping.
                try
                    model.modeHead.classifier = fitcensemble(Z,modeIdx, ...
                        'Method','Bag','NumLearningCycles',nCycles, ...
                        'Learners',tree,'ClassNames',active(:));
                    usedMethod = 'BagFallback';
                    probabilityMethod = 'BagPosterior';
                    model.params.modeBoostFailureIdentifier = ...
                        boostException.identifier;
                catch
                    rethrow(boostException);
                end
            end
            model.params.modeMethod = usedMethod;
            model.params.modeProbabilityMethod = probabilityMethod;
        end
        model.params.modePriorWeight = localNonnegativeScalar(cfg, ...
            'modePriorWeight',0.05);
end
end

function [head,params] = localFitECOCSVM(Z,modeIdx,modeCounts,cfg)
active = find(modeCounts>0);
head = struct('activeClasses',active);
params = struct();
params.modeKernelScale = localPositiveScalar(cfg,'modeKernelScale',1);
params.modeBoxConstraint = localPositiveScalar(cfg,'modeBoxConstraint',1);
params.modePriorWeight = localNonnegativeScalar(cfg,'modePriorWeight',0.05);
params.modeScoreTemperature = localPositiveScalar(cfg, ...
    'modeScoreTemperature',1);
fitPosterior = localLogicalScalar(cfg,'modeFitPosterior',true);
params.modeFitPosteriorRequested = double(fitPosterior);
posteriorMinPerClass = localPositiveInteger(cfg, ...
    'modePosteriorMinPerClass',10);
params.modePosteriorMinPerClass = posteriorMinPerClass;
if numel(active)==1
    head.type = 'Prior';
    head.posteriorCalibrated = false;
    params.modeProbabilityMethod = 'Prior';
    return;
end
learner = templateSVM('KernelFunction','gaussian', ...
    'KernelScale',params.modeKernelScale, ...
    'BoxConstraint',params.modeBoxConstraint,'Standardize',false);
head.type = 'ECOCSVM';
head.posteriorCalibrated = false;
activeCounts = modeCounts(active);
if fitPosterior && min(activeCounts)>=posteriorMinPerClass
    try
        head.classifier = fitcecoc(Z,modeIdx,'Learners',learner, ...
            'Coding','onevsone','ClassNames',active(:), ...
            'FitPosterior',true);
        head.posteriorCalibrated = true;
    catch posteriorException
        % Posterior fitting performs internal calibration and can fail when
        % a rare class cannot support those folds.  Refit once without the
        % calibration layer; the failure remains explicit in the audit row.
        head.classifier = fitcecoc(Z,modeIdx,'Learners',learner, ...
            'Coding','onevsone','ClassNames',active(:));
        params.modePosteriorFailureIdentifier = ...
            posteriorException.identifier;
    end
else
    head.classifier = fitcecoc(Z,modeIdx,'Learners',learner, ...
        'Coding','onevsone','ClassNames',active(:));
    if fitPosterior
        params.modePosteriorFailureIdentifier = ...
            'GFRP:InsufficientClassSupportForPosterior';
    end
end
if head.posteriorCalibrated
    params.modeProbabilityMethod = 'ECOC_Posterior';
else
    params.modeProbabilityMethod = 'Softmax_NegLoss';
end
end

function scale = localResponseScale(y)
scale = std(double(y(:)),0);
if ~isfinite(scale) || scale<1e-9
    scale = max(1e-6,mean(abs(double(y(:))))*1e-3);
end
end

function out = localMergeStruct(out,addition)
names = fieldnames(addition);
for i=1:numel(names)
    out.(names{i}) = addition.(names{i});
end
end

function localRequireToolbox(functionNames,family)
available = true;
try
    available = logical(license('test','Statistics_Toolbox'));
catch
    % Let function discovery decide in deployed installations.
end
for i=1:numel(functionNames)
    available = available && exist(functionNames{i},'file')~=0;
end
if ~available
    error('GFRP:Baseline:Toolbox', ...
        '%s requires Statistics and Machine Learning Toolbox.',family);
end
end

function [W,iterations] = localFitSoftmax(A,modeIdx,active,lambda,maxIter)
n = size(A,1);
k = numel(active);
Y = zeros(n,k);
for j = 1:k
    Y(:,j) = double(modeIdx==active(j));
end
W = zeros(size(A,2),k);
W(1,:) = log(sum(Y,1)/n);
penaltyMask = [0; ones(size(A,2)-1,1)];
% The multinomial log-loss Hessian is bounded by this training-only
% Lipschitz constant; fixed gradient steps therefore remain stable.
step = 1/(0.5*norm(A,2)^2/n + lambda);
for iterations = 1:maxIter
    logits = A*W;
    logits = bsxfun(@minus,logits,max(logits,[],2));
    P = exp(logits);
    P = bsxfun(@rdivide,P,sum(P,2));
    gradient = (A'*(P-Y))/n + lambda*bsxfun(@times,penaltyMask,W);
    delta = step*gradient;
    W = W-delta;
    if max(abs(delta(:))) < 1e-8
        break;
    end
end
end

function [V,names] = localNumericalFeatures(X)
required = {'t_gfrp_mm','t_gfm_mm','t_gfs_mm','d_mm','e_mm','w_mm', ...
    'e_over_d','w_over_d','gfs_layer_count'};
if ~all(ismember(required,X.Properties.VariableNames))
    error('GFRP:Baseline:Features', ...
        'X lacks one or more required pre-failure geometry columns.');
end
for j = 1:numel(required)
    a = X.(required{j});
    if ~isnumeric(a) || ~isreal(a) || numel(a) ~= height(X) || ...
            any(~isfinite(a(:)))
        error('GFRP:Baseline:Features', ...
            'Feature %s must contain finite numeric values.',required{j});
    end
end
t = double(X.t_gfrp_mm(:));
tg = double(X.t_gfs_mm(:));
d = double(X.d_mm(:));
e = double(X.e_mm(:));
w = double(X.w_mm(:));
if any(t <= 0 | d <= 0 | e <= 0 | w <= d | tg < 0)
    error('GFRP:Baseline:Geometry', ...
        'Geometry must have t>0, d>0, e>0, w>d, and t_gfs>=0.');
end
% Mechanically motivated areas (mm^2) are still predictors, not fitted
% material strengths. Bolt diameter is a proxy for the unreported hole
% diameter in the nominal net-width/end-ligament features.
ligament = max(e-d/2,0);
V = [t.*d, t.*(w-d), 2*t.*ligament, ...
     tg.*d, tg.*(w-d), 2*tg.*ligament, ...
     t, tg, d, double(X.e_over_d(:)),double(X.w_over_d(:)), ...
     double(X.gfs_layer_count(:)), double(X.t_gfm_mm(:))./t];
names = {'baseBearingArea','baseNetWidthArea','baseEndLigamentArea', ...
    'gfsBearingArea','gfsNetWidthArea','gfsEndLigamentArea', ...
    'baseThickness','gfsThickness','boltDiameter','eOverD','wOverD', ...
    'gfsLayerCount','gfmFraction'};
end

function values = localLabels(X,name)
if ~ismember(name,X.Properties.VariableNames)
    error('GFRP:Baseline:Features','X lacks %s.',name);
end
values = strtrim(string(X.(name)));
values = values(:);
if any(ismissing(values) | strlength(values)==0)
    error('GFRP:Baseline:Features','Feature %s contains a blank.',name);
end
end

function O = localOneHot(values,levels)
O = zeros(numel(values),numel(levels));
for j = 1:numel(levels)
    O(:,j) = double(values==levels(j));
end
end

function D2 = localSquaredDistances(A,B)
D2 = bsxfun(@plus,sum(A.^2,2),sum(B.^2,2)') - 2*(A*B');
D2 = max(D2,0);
end

function val = localPositiveScalar(cfg,name,default)
val = localNumericScalar(cfg,name,default);
if val <= 0
    error('GFRP:Baseline:Config','cfg.%s must be positive.',name);
end
end

function val = localNonnegativeScalar(cfg,name,default)
val = localNumericScalar(cfg,name,default);
if val < 0
    error('GFRP:Baseline:Config','cfg.%s must be nonnegative.',name);
end
end

function val = localPositiveInteger(cfg,name,default)
val = localPositiveScalar(cfg,name,default);
if val ~= round(val)
    error('GFRP:Baseline:Config','cfg.%s must be an integer.',name);
end
end

function val = localNonnegativeInteger(cfg,name,default)
val = localNonnegativeScalar(cfg,name,default);
if val ~= round(val)
    error('GFRP:Baseline:Config','cfg.%s must be an integer.',name);
end
end

function val = localNumericScalar(cfg,name,default)
if isfield(cfg,name) && ~isempty(cfg.(name))
    val = cfg.(name);
else
    val = default;
end
if ~isnumeric(val) || ~isreal(val) || ~isscalar(val) || ~isfinite(val)
    error('GFRP:Baseline:Config','cfg.%s must be a finite number.',name);
end
val = double(val);
end

function val = localLogicalScalar(cfg,name,default)
if isfield(cfg,name) && ~isempty(cfg.(name))
    val = cfg.(name);
else
    val = default;
end
if ~isscalar(val) || ~(islogical(val) || ...
        (isnumeric(val) && isreal(val) && isfinite(val) && ismember(val,[0 1])))
    error('GFRP:Baseline:Config','cfg.%s must be a scalar logical.',name);
end
val = logical(val);
end
