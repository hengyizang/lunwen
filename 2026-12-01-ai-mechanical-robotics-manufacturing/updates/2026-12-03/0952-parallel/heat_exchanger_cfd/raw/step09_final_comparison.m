fprintf('\n[8/8] Nihai model tablosu ve yayin grafigi hazirlaniyor...\n');

if ~exist('projectDir', 'var')
    projectDir = fileparts(mfilename('fullpath'));
end
if ~exist('resultsDir', 'var')
    resultsDir = fullfile(projectDir, 'matlab_results');
end

pilotModelFile = fullfile(resultsDir, 'pilot_models.mat');
physicsModelFile = fullfile(resultsDir, 'physics_guided_models.mat');
if ~isfile(pilotModelFile) || ~isfile(physicsModelFile)
    error(['Gerekli model dosyalari bulunamadi. Once step03_train_pilot_models.m ' ...
        've step08_physics_guided_models.m dosyalarini calistirin.']);
end

load(pilotModelFile, 'ModelMetrics', 'OOFPredictions');
load(physicsModelFile, 'PhysicsModelMetrics', 'PhysicsOOFPredictions');

dpTarget = "DeltaP_Pa";
dpModel = "Additive_RSM";
mdTarget = "Max_Deviation";
mdModel = "GPR";

dpMetric = ModelMetrics(string(ModelMetrics.Target) == dpTarget & ...
    string(ModelMetrics.Model) == dpModel, :);
mdMetric = PhysicsModelMetrics(string(PhysicsModelMetrics.Target) == mdTarget & ...
    string(PhysicsModelMetrics.Model) == mdModel, :);
dpPred = OOFPredictions(string(OOFPredictions.Target) == dpTarget & ...
    string(OOFPredictions.Model) == dpModel, :);
mdPred = PhysicsOOFPredictions(string(PhysicsOOFPredictions.Target) == mdTarget & ...
    string(PhysicsOOFPredictions.Model) == mdModel, :);

assert(height(dpMetric) == 1 && height(mdMetric) == 1, ...
    'Secilen model metrikleri benzersiz olarak bulunamadi.');
assert(height(dpPred) == 36 && height(mdPred) == 36, ...
    'Beklenen 36 out-of-fold tahmin bulunamadi.');

dpRange = max(dpPred.Observed) - min(dpPred.Observed);
mdRange = max(mdPred.Observed) - min(mdPred.Observed);

FinalModelMetrics = table( ...
    ["Pressure drop"; "Maximum flow deviation"], ...
    ["Additive RSM"; "Gaussian process regression"], ...
    ["Pa"; "dimensionless"], ...
    [dpMetric.RMSE; mdMetric.RMSE], ...
    [dpMetric.MAE; mdMetric.MAE], ...
    [dpMetric.R2; mdMetric.R2], ...
    [dpMetric.RMSE / dpRange; mdMetric.RMSE / mdRange], ...
    [dpMetric.ValidOOFCount; mdMetric.ValidOOFCount], ...
    'VariableNames', {'Target','SelectedModel','Unit','RMSE','MAE','R2', ...
    'NRMSE_Range','ValidOOFCount'});

writetable(FinalModelMetrics, ...
    fullfile(resultsDir, 'final_model_metrics.csv'));

figure('Color', 'w', 'Position', [80 80 1250 760]);
tiledlayout(2, 2, 'Padding', 'compact', 'TileSpacing', 'compact');

% (a) Pressure-drop model comparison
nexttile;
Mdp = ModelMetrics(string(ModelMetrics.Target) == dpTarget, :);
plotModelBars(Mdp, dpModel, [0 1.12]);
ylabel('Out-of-fold R^2');
title('(a) Pressure-drop model comparison');

% (b) Pressure-drop parity plot
nexttile;
plotParity(dpPred.Observed, dpPred.Predicted, dpPred.CVFold, false);
xlabel('Observed pressure drop (Pa)');
ylabel('Out-of-fold predicted pressure drop (Pa)');
title('(b) Pressure drop - Additive RSM');

% (c) Maximum flow-deviation model comparison
nexttile;
Mmd = PhysicsModelMetrics(string(PhysicsModelMetrics.Target) == mdTarget, :);
plotModelBars(Mmd, mdModel, [-3 1.05]);
ylabel('Out-of-fold R^2');
title('(c) Maximum flow-deviation model comparison');

% (d) Maximum-deviation parity plot in percent
nexttile;
plotParity(100 .* mdPred.Observed, 100 .* mdPred.Predicted, ...
    mdPred.CVFold, true);
xlabel('Observed maximum deviation (%)');
ylabel('Out-of-fold predicted maximum deviation (%)');
title('(d) Maximum flow deviation - GPR');

set(findall(gcf, '-property', 'FontName'), 'FontName', 'Times New Roman');
set(findall(gcf, '-property', 'FontSize'), 'FontSize', 10);

exportgraphics(gcf, fullfile(resultsDir, ...
    'final_model_comparison.png'), 'Resolution', 300);
savefig(gcf, fullfile(resultsDir, 'final_model_comparison.fig'));

disp(FinalModelMetrics);
fprintf(['Nihai sekil kaydedildi: matlab_results/final_model_comparison.png\n' ...
    'Nihai tablo kaydedildi: matlab_results/final_model_metrics.csv\n']);

function plotModelBars(metricTable, selectedModel, yLimits)
modelLabels = replace(string(metricTable.Model), "_", " ");
categoriesInOrder = categorical(modelLabels, modelLabels);

barColors = repmat([0.68 0.68 0.68], height(metricTable), 1);
selected = string(metricTable.Model) == selectedModel;
barColors(selected, :) = [0.18 0.46 0.71];

b = bar(categoriesInOrder, metricTable.R2, 'FaceColor', 'flat');
b.CData = barColors;

% Show the pooled out-of-fold R^2 values directly on the bars.
ySpan = yLimits(2) - yLimits(1);
labelOffset = 0.025 * ySpan;
for k = 1:height(metricTable)
    if metricTable.R2(k) >= 0
        labelY = metricTable.R2(k) + labelOffset;
        verticalAlignment = 'bottom';
    else
        labelY = metricTable.R2(k) - labelOffset;
        verticalAlignment = 'top';
    end
    text(categoriesInOrder(k), labelY, sprintf('%.3f', metricTable.R2(k)), ...
        'HorizontalAlignment', 'center', ...
        'VerticalAlignment', verticalAlignment, ...
        'FontSize', 9);
end

xtickangle(22);
yline(0, 'k-', 'LineWidth', 0.8);
ylim(yLimits);
grid on;
end

function plotParity(observed, predicted, fold, usePercent)
valid = isfinite(observed) & isfinite(predicted);
observed = observed(valid);
predicted = predicted(valid);
fold = fold(valid);

scatter(observed, predicted, 45, fold, 'filled');
hold on;
limits = [min([observed; predicted]), max([observed; predicted])];
padding = 0.04 * max(limits(2) - limits(1), eps);
limits = [limits(1) - padding, limits(2) + padding];
plot(limits, limits, 'k--', 'LineWidth', 1.2);
xlim(limits);
ylim(limits);
axis square;
grid on;
colormap(turbo(12));
caxis([1 12]);
cb = colorbar;
cb.Ticks = 1:12;
cb.Label.String = 'Held-out geometry fold';
if usePercent
    xtickformat('%.1f');
    ytickformat('%.1f');
end
end
