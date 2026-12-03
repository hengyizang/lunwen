function result = gfrp_grouped_shap(predictor,XBackground,XExplain,opts)
%GFRP_GROUPED_SHAP Exact five-group interventional Shapley decomposition.
%   result = gfrp_grouped_shap(predictor,XBackground,XExplain,opts)
%   accepts either a fitted package model struct (recommended) or a
%   function handle returning
%       [failureLoad_kN, failureModeProbability] = predictor(X)
%   where the probability output has seven columns (Modes 1--7). Model
%   structs are evaluated directly through gfrp_predict_family, avoiding
%   release-dependent anonymous-function multiple-output behaviour.
%
%   The Shapley sum is exact over all 2^5 coalitions. Expectations use a
%   deterministic subset of XBackground; set opts.backgroundMaxRows=Inf to
%   use the complete empirical background. For leakage-safe OOF analysis,
%   XBackground MUST contain only the outer-training rows and XExplain only
%   the corresponding outer-validation rows.
%
%   The five players are physical primitive groups: base laminate, GFS
%   reinforcement, bolt diameter, end distance, and width. e_over_d and
%   w_over_d are recomputed for every hybrid table. This both prevents
%   double-counting derived variables and preserves their algebraic link.
%
%   Options (all optional):
%     backgroundMaxRows  positive integer or Inf (default 64)
%     backgroundGroupID  one configuration ID per XBackground row; when
%                        supplied, at most one row per group is retained
%                        before backgroundMaxRows is applied
%     maxBatchRows       positive integer (default 20000)
%     modelName          scalar text (default "LMCCL")
%     foldID             finite numeric scalar or NaN (default NaN)
%     additivityToleranceLoad_kN  nonnegative scalar; default is
%                        1e-8*max(1,max(abs(predicted load)))
%     additivityToleranceMode_prob nonnegative scalar (default 1e-10)
%
%   This implementation requires base MATLAB only; it deliberately does
%   not call the release-dependent shapley function.

if nargin < 4 || isempty(opts)
    opts = struct();
end
if ~(isa(predictor,'function_handle') || (isstruct(predictor) && isscalar(predictor)))
    error('GFRP:SHAP:Predictor', ...
        'predictor must be a function handle or a scalar fitted-model struct.');
end
if ~istable(XBackground) || ~istable(XExplain)
    error('GFRP:SHAP:InputType','XBackground and XExplain must be tables.');
end
if height(XBackground) < 1 || height(XExplain) < 1
    error('GFRP:SHAP:EmptyInput','Background and explanation tables must be nonempty.');
end
if ~isstruct(opts) || ~isscalar(opts)
    error('GFRP:SHAP:Options','opts must be a scalar struct.');
end

groups = gfrp_shap_groups();
validateColumnsAndTypes(XBackground,XExplain,groups);
backgroundMaxRows = getPositiveIntegerOrInf(opts,'backgroundMaxRows',64);
maxBatchRows = getPositiveIntegerOrInf(opts,'maxBatchRows',20000);
if isinf(maxBatchRows)
    maxBatchRows = realmax;
end
modelName = getTextOption(opts,'modelName','LMCCL');
foldID = getFoldOption(opts);

nTrain = height(XBackground);
[backgroundGroupID,nTrainGroups] = getBackgroundGroups(opts,nTrain);
backgroundIndex = selectBackground(nTrain,backgroundMaxRows,backgroundGroupID);
XBackground = XBackground(backgroundIndex,:);
nBackground = height(XBackground);
nExplain = height(XExplain);
nGroups = numel(groups);
nCoalitions = 2^nGroups;
coalitionMasks = (0:nCoalitions-1).';

% Store the cooperative-game values in compact arrays. Column 1 is load;
% columns 2:8 are failure-mode probabilities.
gameValue = NaN(nExplain,8,nCoalitions);
explainBatchSize = max(1,floor(maxBatchRows/nBackground));
for c = 1:nCoalitions
    mask = coalitionMasks(c);
    for firstRow = 1:explainBatchSize:nExplain
        lastRow = min(nExplain,firstRow+explainBatchSize-1);
        ix = firstRow:lastRow;
        hybrid = makeHybridTable(XBackground,XExplain(ix,:),groups,mask);
        [loadHat,modeProb] = invokePredictor(predictor,hybrid);
        [loadHat,modeProb] = validatePrediction(loadHat,modeProb,height(hybrid));
        nHere = numel(ix);
        gameValue(ix,1,c) = mean(reshape(loadHat,nBackground,nHere),1).';
        for k = 1:7
            pk = reshape(modeProb(:,k),nBackground,nHere);
            gameValue(ix,k+1,c) = mean(pk,1).';
        end
    end
end

phi = zeros(nExplain,8,nGroups);
for j = 1:nGroups
    for c = 1:nCoalitions
        mask = coalitionMasks(c);
        if bitget(mask,j) ~= 0
            continue;
        end
        coalitionSize = sum(bitget(mask,1:nGroups));
        weight = factorial(coalitionSize)*factorial(nGroups-coalitionSize-1) ...
            / factorial(nGroups);
        withGroup = bitset(mask,j,1);
        phi(:,:,j) = phi(:,:,j) + weight * ...
            (gameValue(:,:,withGroup+1)-gameValue(:,:,c));
    end
end

base = gameValue(:,:,1);
prediction = gameValue(:,:,end);
reconstruction = base + sum(phi,3);
additivityError = reconstruction-prediction;
defaultLoadTolerance = 1e-8*max(1,max(abs(prediction(:,1))));
loadTolerance = getNonnegativeOption(opts, ...
    'additivityToleranceLoad_kN',defaultLoadTolerance);
modeTolerance = getNonnegativeOption(opts, ...
    'additivityToleranceMode_prob',1e-10);
maxLoadError = max(abs(additivityError(:,1)));
maxModeError = max(max(abs(additivityError(:,2:8))));
if maxLoadError > loadTolerance
    error('GFRP:SHAP:AdditivityLoad', ...
        'Load SHAP additivity error %.6g kN exceeds tolerance %.6g kN.', ...
        maxLoadError,loadTolerance);
end
if maxModeError > modeTolerance
    error('GFRP:SHAP:AdditivityMode', ...
        'Mode SHAP additivity error %.6g exceeds tolerance %.6g.', ...
        maxModeError,modeTolerance);
end

result = struct();
if isempty(backgroundGroupID)
    backgroundDescription = 'empirical fold-training-row background';
else
    backgroundDescription = [ ...
        'one frozen-order row per fold-training configuration before ', ...
        'a deterministic evenly-spaced cap'];
end
result.method = ['Exact grouped interventional Shapley values over all ', ...
    '32 coalitions; ',backgroundDescription];
result.model_name = modelName;
result.fold_id = foldID;
result.group_keys = {groups.key};
result.group_names = {groups.label};
result.group_variables = {groups.variables};
result.background_index = backgroundIndex(:);
if isempty(backgroundGroupID)
    result.background_group_id = strings(0,1);
else
    result.background_group_id = backgroundGroupID(backgroundIndex);
end
result.background_count = nBackground;
result.training_count = nTrain;
result.training_group_count = nTrainGroups;
result.background_group_balanced = ~isempty(backgroundGroupID);
result.explanation_count = nExplain;
result.background_max_rows = backgroundMaxRows;
result.coalition_masks = coalitionMasks;
result.base_load_kN = base(:,1);
result.value_load_kN = reshape(phi(:,1,:),nExplain,nGroups);
result.predicted_load_kN = prediction(:,1);
result.reconstructed_load_kN = reconstruction(:,1);
result.additivity_error_load_kN = additivityError(:,1);
result.additivity_tolerance_load_kN = loadTolerance;
result.base_mode_probability = base(:,2:8);
result.value_mode_probability = phi(:,2:8,:);
result.value_mode_probability = permute(result.value_mode_probability,[1,3,2]);
result.predicted_mode_probability = prediction(:,2:8);
result.reconstructed_mode_probability = reconstruction(:,2:8);
result.additivity_error_mode_probability = additivityError(:,2:8);
result.additivity_tolerance_mode_probability = modeTolerance;
end

function [loadHat,modeProb] = invokePredictor(predictor,X)
if isstruct(predictor)
    [loadHat,modeProb] = gfrp_predict_family(predictor,X);
else
    [loadHat,modeProb] = predictor(X);
end
end

function hybrid = makeHybridTable(background,explain,groups,mask)
% Row order is B background rows for explain row 1, then B for row 2, ...
nBackground = height(background);
nExplain = height(explain);
backgroundRows = repmat((1:nBackground).',nExplain,1);
explainRows = repelem((1:nExplain).',nBackground,1);
hybrid = background(backgroundRows,:);
for j = 1:numel(groups)
    if bitget(mask,j) == 0
        continue;
    end
    names = groups(j).variables;
    for v = 1:numel(names)
        name = names{v};
        hybrid.(name) = explain.(name)(explainRows,:);
    end
end

% Derived predictors are deterministic functions, never separate players.
if ismember('e_over_d',hybrid.Properties.VariableNames)
    hybrid.e_over_d = double(hybrid.e_mm)./double(hybrid.d_mm);
end
if ismember('w_over_d',hybrid.Properties.VariableNames)
    hybrid.w_over_d = double(hybrid.w_mm)./double(hybrid.d_mm);
end
if any(double(hybrid.d_mm)<=0) || ...
        any(double(hybrid.e_mm)<=double(hybrid.d_mm)/2) || ...
        any(double(hybrid.w_mm)<=double(hybrid.d_mm))
    error('GFRP:SHAP:PhysicalDomain', ...
        ['A background/explanation intervention produced invalid geometry. ', ...
         'Review the physical support before interpreting interventional SHAP.']);
end
end

function [loadHat,modeProb] = validatePrediction(loadHat,modeProb,nRows)
if ~isnumeric(loadHat) || ~isreal(loadHat) || numel(loadHat)~=nRows
    error('GFRP:SHAP:LoadShape','Predictor load output must have one real value per row.');
end
loadHat = double(loadHat(:));
if any(~isfinite(loadHat))
    error('GFRP:SHAP:LoadFinite','Predictor returned a nonfinite load.');
end
if ~isnumeric(modeProb) || ~isreal(modeProb) || ~ismatrix(modeProb) || ...
        size(modeProb,1)~=nRows || size(modeProb,2)~=7
    error('GFRP:SHAP:ModeShape','Predictor must return an n-by-7 mode matrix.');
end
modeProb = double(modeProb);
if any(~isfinite(modeProb(:))) || any(modeProb(:)<-1e-10) ...
        || any(abs(sum(modeProb,2)-1)>1e-7)
    error('GFRP:SHAP:ModeProbability', ...
        'Mode outputs must be finite, nonnegative probabilities summing to one.');
end
modeProb = max(0,modeProb);
modeProb = bsxfun(@rdivide,modeProb,sum(modeProb,2));
end

function validateColumnsAndTypes(background,explain,groups)
backgroundNames = background.Properties.VariableNames;
explainNames = explain.Properties.VariableNames;
for j = 1:numel(groups)
    names = groups(j).variables;
    for v = 1:numel(names)
        name = names{v};
        if ~ismember(name,backgroundNames) || ~ismember(name,explainNames)
            error('GFRP:SHAP:MissingColumn','Both tables require %s.',name);
        end
        if ~strcmp(class(background.(name)),class(explain.(name)))
            error('GFRP:SHAP:ColumnType', ...
                'Column %s has different classes in the two tables.',name);
        end
    end
end
requiredGeometry = {'d_mm','e_mm','w_mm'};
for j = 1:numel(requiredGeometry)
    name = requiredGeometry{j};
    if ~isnumeric(background.(name)) || ~isnumeric(explain.(name))
        error('GFRP:SHAP:GeometryType','%s must be numeric.',name);
    end
end
end

function index = selectBackground(nRows,maxRows,groupID)
candidate = (1:nRows).';
if ~isempty(groupID)
    [~,firstInGroup] = unique(groupID,'stable');
    candidate = candidate(firstInGroup);
end
% Deterministic, evenly spaced empirical support; no global RNG mutation.
if isinf(maxRows) || maxRows >= numel(candidate)
    index = candidate;
    return;
end
nKeep = double(maxRows);
if nKeep==1
    position = ceil(numel(candidate)/2);
else
    position = round(linspace(1,numel(candidate),nKeep)).';
end
index = candidate(position);
end

function [groupID,nGroups] = getBackgroundGroups(opts,nRows)
groupID = strings(0,1);
nGroups = NaN;
if ~isfield(opts,'backgroundGroupID') || isempty(opts.backgroundGroupID)
    return;
end
raw = opts.backgroundGroupID;
if ~(isnumeric(raw) || islogical(raw) || isstring(raw) || iscellstr(raw) ...
        || iscategorical(raw) || ischar(raw))
    error('GFRP:SHAP:Option', ...
        'opts.backgroundGroupID must be a vector of configuration IDs.');
end
if isnumeric(raw) && any(~isfinite(raw(:)))
    error('GFRP:SHAP:Option', ...
        'opts.backgroundGroupID cannot contain NaN or Inf.');
end
groupID = string(raw(:));
if numel(groupID)~=nRows || any(ismissing(groupID)) || any(strlength(groupID)==0)
    error('GFRP:SHAP:Option', ...
        'opts.backgroundGroupID requires one nonmissing ID per background row.');
end
nGroups = numel(unique(groupID));
end

function value = getPositiveIntegerOrInf(opts,name,default)
value = default;
if isfield(opts,name)
    value = opts.(name);
end
if ~isnumeric(value) || ~isscalar(value) || ~isreal(value) || isnan(value) ...
        || value<=0 || (~isinf(value) && value~=floor(value))
    error('GFRP:SHAP:Option','opts.%s must be a positive integer or Inf.',name);
end
value = double(value);
end

function value = getNonnegativeOption(opts,name,default)
value = default;
if isfield(opts,name)
    value = opts.(name);
end
if ~isnumeric(value) || ~isscalar(value) || ~isreal(value) ...
        || ~isfinite(value) || value<0
    error('GFRP:SHAP:Option','opts.%s must be a finite nonnegative scalar.',name);
end
value = double(value);
end

function value = getTextOption(opts,name,default)
value = default;
if isfield(opts,name)
    value = opts.(name);
end
if ~(ischar(value) || (isstring(value) && isscalar(value) && ~ismissing(value)))
    error('GFRP:SHAP:Option','opts.%s must be scalar text.',name);
end
value = char(value);
end

function value = getFoldOption(opts)
value = NaN;
if isfield(opts,'foldID')
    value = opts.foldID;
end
if ~isnumeric(value) || ~isscalar(value) || ~isreal(value) ...
        || ~(isfinite(value) || isnan(value))
    error('GFRP:SHAP:Option','opts.foldID must be a finite scalar or NaN.');
end
value = double(value);
end
