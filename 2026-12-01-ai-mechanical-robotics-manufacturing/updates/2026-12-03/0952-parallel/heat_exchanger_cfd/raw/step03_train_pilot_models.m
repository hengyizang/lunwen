fprintf('\n[3/5] Pilot regresyon modelleri eğitiliyor...\n');

if ~exist('resultsDir', 'var')
    projectDir = fileparts(mfilename('fullpath'));
    resultsDir = fullfile(projectDir, 'matlab_results');
end
if ~exist('PilotData', 'var') || ~ismember('CVFold', PilotData.Properties.VariableNames)
    load(fullfile(resultsDir, 'pilot_data_with_folds.mat'), 'PilotData', 'nFolds');
end

predictorNames = ["Mass_Flow_In_kg_s", "A_mm", "D_in_mm", ...
    "D_collector_mm", "L_mm", "N_outlets"];
Xall = PilotData{:, predictorNames};
isConstant = range(Xall, 1) < 1e-12;
predictorNames = predictorNames(~isConstant);
Xall = Xall(:, ~isConstant);

targetNames = ["DeltaP_Pa", "CV_Flow"];
modelNames = ["Additive_RSM", "GPR", "Bagged_Trees", "LSBoost", "Gaussian_SVR"];
metricsRows = {};
predictionRows = {};
finalModels = struct();

for t = 1:numel(targetNames)
    targetName = targetNames(t);
    y = PilotData{:, targetName};
    for m = 1:numel(modelNames)
        modelName = modelNames(m);
        yHat = nan(size(y));
        foldError = strings(0, 1);
        for fold = 1:nFolds
            isTest = PilotData.CVFold == fold;
            isTrain = ~isTest;
            try
                mdl = fitOneModel(modelName, Xall(isTrain, :), y(isTrain));
                yHat(isTest) = predictOneModel(mdl, Xall(isTest, :));
            catch ME
                foldError(end+1, 1) = "Fold " + fold + ": " + string(ME.message); %#ok<SAGROW>
            end
        end

        valid = isfinite(y) & isfinite(yHat);
        if nnz(valid) >= 3
            rmse = sqrt(mean((y(valid) - yHat(valid)).^2));
            mae = mean(abs(y(valid) - yHat(valid)));
            denominator = sum((y(valid) - mean(y(valid))).^2);
            r2 = 1 - sum((y(valid) - yHat(valid)).^2) / denominator;
        else
            rmse = NaN; mae = NaN; r2 = NaN;
        end
        metricsRows(end+1, :) = {char(targetName), char(modelName), rmse, mae, r2, ...
            nnz(valid), strjoin(foldError, ' | ')}; %#ok<SAGROW>

        for i = 1:height(PilotData)
            predictionRows(end+1, :) = {char(targetName), char(modelName), ...
                char(string(PilotData.Run_ID(i))), char(string(PilotData.Geometry_ID(i))), ...
                PilotData.CVFold(i), y(i), yHat(i)}; %#ok<SAGROW>
        end

        try
            finalModels.(char(targetName)).(char(modelName)) = fitOneModel(modelName, Xall, y);
        catch ME
            warning('Final model kurulamadı (%s, %s): %s', targetName, modelName, ME.message);
        end
    end
end

ModelMetrics = cell2table(metricsRows, 'VariableNames', ...
    {'Target','Model','RMSE','MAE','R2','ValidOOFCount','Errors'});
OOFPredictions = cell2table(predictionRows, 'VariableNames', ...
    {'Target','Model','Run_ID','Geometry_ID','CVFold','Observed','Predicted'});

writetable(ModelMetrics, fullfile(resultsDir, 'model_metrics.csv'));
writetable(OOFPredictions, fullfile(resultsDir, 'oof_predictions.csv'));
save(fullfile(resultsDir, 'pilot_models.mat'), 'finalModels', 'ModelMetrics', ...
    'OOFPredictions', 'predictorNames');
disp(ModelMetrics);

function mdl = fitOneModel(modelName, X, y)
switch string(modelName)
    case "Additive_RSM"
        mdl = struct('Kind', 'Additive_RSM', ...
            'Core', fitlm(additiveFeatures(X), y, 'linear'));
    case "GPR"
        mdl = fitrgp(X, y, 'KernelFunction', 'ardsquaredexponential', ...
            'Standardize', true);
    case "Bagged_Trees"
        learner = templateTree('MinLeafSize', 3);
        mdl = fitrensemble(X, y, 'Method', 'Bag', 'Learners', learner, ...
            'NumLearningCycles', 200);
    case "LSBoost"
        learner = templateTree('MinLeafSize', 3);
        mdl = fitrensemble(X, y, 'Method', 'LSBoost', 'Learners', learner, ...
            'NumLearningCycles', 200, 'LearnRate', 0.05);
    case "Gaussian_SVR"
        mdl = fitrsvm(X, y, 'KernelFunction', 'gaussian', ...
            'KernelScale', 'auto', 'Standardize', true);
    otherwise
        error('Bilinmeyen model: %s', modelName);
end
end

function yHat = predictOneModel(mdl, X)
if isstruct(mdl) && isfield(mdl, 'Kind') && strcmp(mdl.Kind, 'Additive_RSM')
    yHat = predict(mdl.Core, additiveFeatures(X));
else
    yHat = predict(mdl, X);
end
end

function Phi = additiveFeatures(X)
% OFAT veri yapısında geometri-geometri etkileşimleri gözlenmediği için
% A*Din, A*Dc ve Din*Dc terimleri kurulmaz. İlk sütun kütlesel debidir.
Phi = [X, X.^2];
if size(X, 2) > 1
    Phi = [Phi, X(:,1).*X(:,2:end)];
end
end
