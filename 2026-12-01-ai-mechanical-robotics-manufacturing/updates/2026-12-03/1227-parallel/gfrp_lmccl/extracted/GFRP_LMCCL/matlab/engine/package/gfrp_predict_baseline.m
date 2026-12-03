function [loadHat,modeProb] = gfrp_predict_baseline(model,X)
%GFRP_PREDICT_BASELINE Predict load and seven failure-mode probabilities.
%   [LOADHAT,MODEPROB] = GFRP_PREDICT_BASELINE(MODEL,X) transforms the
%   X_inputs table with encoding/standardization learned only by
%   GFRP_FIT_BASELINE. MODEPROB has seven columns, Mode 1 through Mode 7.
%   Classes absent from the training data have probability zero.

if ~isstruct(model) || ~isfield(model,'family') || ...
        ~isfield(model,'feature') || ~isfield(model,'modePrior') || ...
        ~isfield(model,'trainZ') || ~isfield(model,'modeHead') || ~istable(X)
    error('GFRP:Baseline:Predict', ...
        'A fitted baseline model and an input table are required.');
end
n = height(X);
if n == 0
    loadHat = zeros(0,1);
    modeProb = zeros(0,7);
    return;
end
Z = localEncode(X,model.feature);
if size(Z,2) ~= size(model.trainZ,2)
    error('GFRP:Baseline:Predict', ...
        'Encoded feature width differs from the fitted model.');
end

switch model.family
    case 'MeanPrior'
        loadHat = repmat(model.meanLoad,n,1);
    case 'Ridge'
        loadHat = [ones(n,1) Z] * model.coefficients;
    case 'KernelRBF'
        D2 = localSquaredDistances(Z,model.trainZ);
        K = exp(-D2/(2*model.params.bandwidth^2));
        loadHat = model.meanLoad + K*model.dualCoefficients;
    case 'KNN'
        D2 = localSquaredDistances(Z,model.trainZ);
        loadHat = zeros(n,1);
        for i = 1:n
            [indices,weights] = localNeighbors(D2(i,:), ...
                model.params.k,model.params.distancePower);
            neighborLoads = model.trainLoads(indices);
            % A row of D2 may retain its row orientation after indexing.
            % Force both vectors to columns before a scalar dot product.
            loadHat(i) = dot(weights(:),neighborLoads(:));
        end
    case 'RandomForest'
        localRequireToolbox({'TreeBagger'},model.family);
        loadHat = double(predict(model.forest,Z));
    case 'SVM_ECOC'
        localRequireToolbox({'fitrsvm','fitcecoc','templateSVM'},model.family);
        loadHat = double(predict(model.regressor,Z));
    case 'GaussianProcess_ECOC'
        localRequireToolbox({'fitrgp','fitcecoc','templateSVM'},model.family);
        loadHat = double(predict(model.regressor,Z));
    case 'BoostedTrees'
        localRequireToolbox({'fitrensemble','fitcensemble','templateTree'}, ...
            model.family);
        loadHat = double(predict(model.regressor,Z));
    otherwise
        error('GFRP:Baseline:Predict','Unknown fitted family.');
end
loadHat = max(double(loadHat(:)),1e-9);
if any(~isfinite(loadHat))
    error('GFRP:Baseline:Predict','The load head returned nonfinite values.');
end

modeProb = zeros(n,7);
switch model.modeHead.type
    case 'Prior'
        modeProb = repmat(model.modePrior,n,1);
    case 'Softmax'
        active = model.modeHead.activeClasses;
        logits = [ones(n,1) Z]*model.modeHead.coefficients;
        logits = bsxfun(@minus,logits,max(logits,[],2));
        exponent = exp(logits);
        modeProb(:,active) = bsxfun(@rdivide,exponent,sum(exponent,2));
    case 'KernelRBF'
        if ~exist('K','var')
            D2 = localSquaredDistances(Z,model.trainZ);
            K = exp(-D2/(2*model.params.bandwidth^2));
        end
        mass = sum(K,2);
        supported = mass > 1e-200;
        modeProb(supported,:) = bsxfun(@rdivide, ...
            K(supported,:)*model.modeHead.trainingIndicators, ...
            mass(supported));
        modeProb(~supported,:) = repmat(model.modePrior,sum(~supported),1);
        alpha = model.params.modePriorWeight;
        modeProb = (modeProb+alpha*repmat(model.modePrior,n,1))/(1+alpha);
    case 'KNN'
        if ~exist('D2','var')
            D2 = localSquaredDistances(Z,model.trainZ);
        end
        alpha = model.params.modePriorWeight;
        for i = 1:n
            [indices,weights] = localNeighbors(D2(i,:), ...
                model.params.modeK,model.params.modePower);
            neighborModes = model.trainModes(indices);
            counts = accumarray(neighborModes(:),weights(:),[7 1])';
            modeProb(i,:) = (counts+alpha*model.modePrior)/(1+alpha);
        end
    case 'RandomForest'
        [~,rawScores] = predict(model.modeHead.forest,Z);
        labels = str2double(string(model.modeHead.forest.ClassNames));
        if any(~isfinite(labels)) || any(labels<1 | labels>7) || ...
                any(labels~=round(labels))
            error('GFRP:Baseline:ClassMapping', ...
                'The classification forest returned invalid class names.');
        end
        modeProb(:,labels) = double(rawScores);
        alpha = model.params.modePriorWeight;
        modeProb = (modeProb+alpha*repmat(model.modePrior,n,1))/(1+alpha);
    case 'ECOCSVM'
        if isfield(model.modeHead,'posteriorCalibrated') && ...
                model.modeHead.posteriorCalibrated
            [~,rawScores,~,posterior] = ...
                predict(model.modeHead.classifier,Z);
            activeScores = posterior;
            conversion = 'nonnegative';
        else
            [~,rawScores] = predict(model.modeHead.classifier,Z);
            activeScores = rawScores;
            conversion = 'softmax';
        end
        labels = localClassIndices(model.modeHead.classifier.ClassNames, ...
            size(rawScores,2));
        temperature = model.params.modeScoreTemperature;
        activeProbability = localScoresToProbability(activeScores, ...
            conversion,temperature,model.modePrior(labels));
        modeProb(:,labels) = activeProbability;
        alpha = model.params.modePriorWeight;
        modeProb = (modeProb+alpha*repmat(model.modePrior,n,1))/(1+alpha);
    case 'BoostedTrees'
        [~,rawScores] = predict(model.modeHead.classifier,Z);
        labels = localClassIndices(model.modeHead.classifier.ClassNames, ...
            size(rawScores,2));
        probabilityMethod = char(string(model.params.modeProbabilityMethod));
        if strcmp(probabilityMethod,'Softmax_AdaBoostM2Scores')
            conversion = 'softmax';
        elseif any(strcmp(probabilityMethod, ...
                {'DoubleLogitPosterior','BagPosterior'}))
            conversion = 'nonnegative';
        else
            error('GFRP:Baseline:Predict', ...
                'Unknown BoostedTrees probability conversion: %s.', ...
                probabilityMethod);
        end
        activeProbability = localScoresToProbability(rawScores, ...
            conversion,1,model.modePrior(labels));
        modeProb(:,labels) = activeProbability;
        alpha = model.params.modePriorWeight;
        modeProb = (modeProb+alpha*repmat(model.modePrior,n,1))/(1+alpha);
    otherwise
        error('GFRP:Baseline:Predict','Unknown probability head.');
end
if any(~isfinite(modeProb(:))) || any(modeProb(:)<0)
    error('GFRP:Baseline:Predict', ...
        'The probability head returned invalid scores.');
end
rowTotal = sum(modeProb,2);
if any(rowTotal<=0)
    error('GFRP:Baseline:Predict','The probability head returned a zero row.');
end
modeProb = bsxfun(@rdivide,modeProb,rowTotal);
end

function labels = localClassIndices(rawLabels,nColumns)
labels = str2double(string(rawLabels));
labels = double(labels(:))';
if numel(labels)~=nColumns || any(~isfinite(labels)) || ...
        any(labels<1 | labels>7) || any(labels~=round(labels)) || ...
        numel(unique(labels))~=numel(labels)
    error('GFRP:Baseline:ClassMapping', ...
        'The toolbox classifier returned invalid class names or score columns.');
end
end

function probability = localScoresToProbability(scores,method,temperature,fallbackPrior)
scores = double(scores);
if ~ismatrix(scores) || isempty(scores)
    error('GFRP:Baseline:Predict', ...
        'The toolbox classifier returned empty scores.');
end
if strcmp(method,'nonnegative')
    probability = zeros(size(scores));
    rowTotal = sum(scores,2);
    valid = all(isfinite(scores),2) & all(scores>=0,2) & ...
        isfinite(rowTotal) & rowTotal>0;
    if any(valid)
        probability(valid,:) = bsxfun(@rdivide,scores(valid,:), ...
            rowTotal(valid));
    end
    if any(~valid)
        fallbackPrior = double(fallbackPrior(:))';
        if numel(fallbackPrior)~=size(scores,2) || ...
                any(~isfinite(fallbackPrior)) || any(fallbackPrior<0) || ...
                sum(fallbackPrior)<=0
            fallbackPrior = ones(1,size(scores,2))/size(scores,2);
        else
            fallbackPrior = fallbackPrior/sum(fallbackPrior);
        end
        probability(~valid,:) = repmat(fallbackPrior,sum(~valid),1);
    end
else
    probability = zeros(size(scores));
    valid = all(isfinite(scores),2);
    if any(valid)
        scaled = scores(valid,:)/temperature;
        scaled = bsxfun(@minus,scaled,max(scaled,[],2));
        active = exp(scaled);
        probability(valid,:) = bsxfun(@rdivide,active,sum(active,2));
    end
    if any(~valid)
        fallbackPrior = double(fallbackPrior(:))';
        if numel(fallbackPrior)~=size(scores,2) || ...
                any(~isfinite(fallbackPrior)) || any(fallbackPrior<0) || ...
                sum(fallbackPrior)<=0
            fallbackPrior = ones(1,size(scores,2))/size(scores,2);
        else
            fallbackPrior = fallbackPrior/sum(fallbackPrior);
        end
        probability(~valid,:) = repmat(fallbackPrior,sum(~valid),1);
    end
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

function Z = localEncode(X,feature)
raw = localNumericalFeatures(X);
if size(raw,2) ~= numel(feature.numericMean)
    error('GFRP:Baseline:Predict','Numerical feature count changed.');
end
numericZ = bsxfun(@rdivide, ...
    bsxfun(@minus,raw,feature.numericMean),feature.numericScale);
grade = localLabels(X,'pgfrp_grade');
stack = localLabels(X,'gfs_stack_code');
Z = [numericZ localOneHot(grade,feature.gradeLevels) ...
    localOneHot(stack,feature.gfsLevels)];
end

function V = localNumericalFeatures(X)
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
ligament = max(e-d/2,0);
V = [t.*d, t.*(w-d), 2*t.*ligament, ...
     tg.*d, tg.*(w-d), 2*tg.*ligament, ...
     t, tg, d, double(X.e_over_d(:)),double(X.w_over_d(:)), ...
     double(X.gfs_layer_count(:)), double(X.t_gfm_mm(:))./t];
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

function [indices,weights] = localNeighbors(distanceSquared,k,power)
% All exact matches contribute equally, even when their count exceeds k.
zeroIndices = find(distanceSquared <= 1e-12);
if ~isempty(zeroIndices)
    indices = zeroIndices(:);
    weights = ones(numel(indices),1)/numel(indices);
    return;
end
[~,order] = sort(distanceSquared(:),'ascend');
indices = order(1:min(k,numel(order)));
indices = indices(:);
% Keep the shared KNN load/mode neighborhood contract column-oriented;
% MATLAB vector indexing can otherwise preserve the source row orientation.
distanceSquared = distanceSquared(:);
distance = sqrt(distanceSquared(indices));
weights = (min(distance)./distance).^power;
weights = weights(:)/sum(weights);
end
