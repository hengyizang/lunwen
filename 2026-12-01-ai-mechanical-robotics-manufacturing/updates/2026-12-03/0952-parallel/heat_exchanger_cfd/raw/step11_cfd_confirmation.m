fprintf('\n[11] Prospective CFD confirmation: frozen ML predictions vs new CFD...\n');

%% ------------------------------------------------------------------------
% Purpose
% Compare the six PRE-CFD frozen surrogate predictions with the six new CFD
% confirmation cases supplied by Yasin.
%
% IMPORTANT:
% 1) This script does NOT refit or tune any model.
% 2) step10_pre_cfd_blind_predictions.m must NOT be rerun after CFD results
%    have been inspected.
% 3) The frozen file matlab_results/preCFD_blind_predictions.csv is used
%    exactly as generated before CFD confirmation.
%% ------------------------------------------------------------------------

if ~exist('projectDir', 'var')
    projectDir = fileparts(mfilename('fullpath'));
end

if ~exist('resultsDir', 'var')
    resultsDir = fullfile(projectDir, 'matlab_results');
end

if ~exist(resultsDir, 'dir')
    error('matlab_results klasoru bulunamadi.');
end

blindFile = fullfile(resultsDir, 'preCFD_blind_predictions.csv');
manifestFile = fullfile(resultsDir, 'preCFD_blind_prediction_manifest.txt');

assert(isfile(blindFile), ...
    ['preCFD_blind_predictions.csv bulunamadi. ' ...
     'Bu dosya CFD sonuclari gorulmeden ONCE step10 ile uretilmis olmaliydi. ' ...
     'CFD sonuclari goruldugu icin step10''u simdi yeniden CALISTIRMAYIN.']);

if ~isfile(manifestFile)
    warning(['preCFD_blind_prediction_manifest.txt bulunamadi. ' ...
        'Tahmin CSV dosyasi kullanilacak; manifest ayrica arsivlenmelidir.']);
end

%% Load frozen predictions
P = readtable(blindFile, 'VariableNamingRule', 'preserve');

requiredPredictionVars = [ ...
    "Case_ID", ...
    "Mass_Flow_In_kg_s", ...
    "D_collector_mm", ...
    "Predicted_DeltaP_Pa", ...
    "Predicted_MD", ...
    "Predicted_MD_pct"];

missingPredictionVars = setdiff(requiredPredictionVars, ...
    string(P.Properties.VariableNames));

assert(isempty(missingPredictionVars), ...
    'Kör tahmin dosyasinda eksik sutunlar: %s', ...
    strjoin(missingPredictionVars, ', '));

assert(height(P) == 6, ...
    'Kör tahmin dosyasinda 6 satir bekleniyordu; bulunan: %d.', height(P));

%% ------------------------------------------------------------------------
% New CFD confirmation data
% Source: Yasin's returned Excel file, "Talep edilen yeni analizler" sheet.
%
% Dc = 19.50 mm:
% q = 0.076: outlets 0.02522, 0.02524, 0.02553 kg/s; DeltaP = 764.02 Pa
% q = 0.092: outlets 0.03066, 0.03049, 0.03082 kg/s; DeltaP = 1086.01 Pa
% q = 0.106: outlets 0.03548, 0.03511, 0.03540 kg/s; DeltaP = 1410.88 Pa
%
% Dc = 20.50 mm:
% q = 0.076: outlets 0.02511, 0.02517, 0.02571 kg/s; DeltaP = 759.019 Pa
% q = 0.092: outlets 0.03051, 0.03043, 0.03105 kg/s; DeltaP = 1080.53 Pa
% q = 0.106: outlets 0.03526, 0.03503, 0.03570 kg/s; DeltaP = 1403.69 Pa
%% ------------------------------------------------------------------------

Case_ID = [
    "VAL_DC1950_Q076"
    "VAL_DC1950_Q092"
    "VAL_DC1950_Q106"
    "VAL_DC2050_Q076"
    "VAL_DC2050_Q092"
    "VAL_DC2050_Q106"
    ];

D_collector_mm = [
    19.50
    19.50
    19.50
    20.50
    20.50
    20.50
    ];

Mass_Flow_In_kg_s = [
    0.076
    0.092
    0.106
    0.076
    0.092
    0.106
    ];

Mass_Flow_Out1_kg_s = [
    0.02522
    0.03066
    0.03548
    0.02511
    0.03051
    0.03526
    ];

Mass_Flow_Out2_kg_s = [
    0.02524
    0.03049
    0.03511
    0.02517
    0.03043
    0.03503
    ];

Mass_Flow_Out3_kg_s = [
    0.02553
    0.03082
    0.03540
    0.02571
    0.03105
    0.03570
    ];

Observed_DeltaP_Pa = [
    764.02
    1086.01
    1410.88
    759.019
    1080.53
    1403.69
    ];

C = table( ...
    Case_ID, ...
    Mass_Flow_In_kg_s, ...
    D_collector_mm, ...
    Mass_Flow_Out1_kg_s, ...
    Mass_Flow_Out2_kg_s, ...
    Mass_Flow_Out3_kg_s, ...
    Observed_DeltaP_Pa);

%% Recalculate CFD distribution metrics from raw outlet flows
n = height(C);

Observed_MD = nan(n, 1);
Observed_MD_pct = nan(n, 1);
Observed_CV_Flow = nan(n, 1);
Observed_CV_Flow_pct = nan(n, 1);
Mass_Balance_Error = nan(n, 1);
Mass_Balance_Error_pct = nan(n, 1);

for i = 1:n
    qIn = C.Mass_Flow_In_kg_s(i);
    qOut = [ ...
        C.Mass_Flow_Out1_kg_s(i), ...
        C.Mass_Flow_Out2_kg_s(i), ...
        C.Mass_Flow_Out3_kg_s(i)];

    idealOutlet = qIn / 3;
    meanOutlet = mean(qOut);

    % Same definition as step07/step08:
    % maximum absolute deviation from ideal equal flow split.
    Observed_MD(i) = max(abs(qOut ./ idealOutlet - 1));
    Observed_MD_pct(i) = 100 .* Observed_MD(i);

    % Population CV, consistent with step01.
    Observed_CV_Flow(i) = std(qOut, 1) ./ meanOutlet;
    Observed_CV_Flow_pct(i) = 100 .* Observed_CV_Flow(i);

    Mass_Balance_Error(i) = (sum(qOut) - qIn) ./ qIn;
    Mass_Balance_Error_pct(i) = 100 .* Mass_Balance_Error(i);
end

C.Observed_MD = Observed_MD;
C.Observed_MD_pct = Observed_MD_pct;
C.Observed_CV_Flow = Observed_CV_Flow;
C.Observed_CV_Flow_pct = Observed_CV_Flow_pct;
C.Mass_Balance_Error = Mass_Balance_Error;
C.Mass_Balance_Error_pct = Mass_Balance_Error_pct;

%% Match CFD cases with the frozen predictions
[isFound, loc] = ismember(C.Case_ID, string(P.Case_ID));

assert(all(isFound), ...
    'Bir veya daha fazla CFD Case_ID kör tahmin dosyasinda bulunamadi.');

F = P(loc, :);

% Protect against accidental case mismatch
assert(all(abs(C.Mass_Flow_In_kg_s - F.Mass_Flow_In_kg_s) < 1e-12), ...
    'Kütlesel debi eslesmesinde hata var.');

assert(all(abs(C.D_collector_mm - F.D_collector_mm) < 1e-12), ...
    'Kolektör capi eslesmesinde hata var.');

%% Detailed confirmation table
ConfirmationDetail = table( ...
    C.Case_ID, ...
    C.D_collector_mm, ...
    C.Mass_Flow_In_kg_s, ...
    C.Mass_Flow_Out1_kg_s, ...
    C.Mass_Flow_Out2_kg_s, ...
    C.Mass_Flow_Out3_kg_s, ...
    C.Mass_Balance_Error_pct, ...
    C.Observed_CV_Flow_pct, ...
    C.Observed_DeltaP_Pa, ...
    F.Predicted_DeltaP_Pa, ...
    C.Observed_MD_pct, ...
    F.Predicted_MD_pct, ...
    'VariableNames', { ...
    'Case_ID', ...
    'D_collector_mm', ...
    'Mass_Flow_In_kg_s', ...
    'Mass_Flow_Out1_kg_s', ...
    'Mass_Flow_Out2_kg_s', ...
    'Mass_Flow_Out3_kg_s', ...
    'Mass_Balance_Error_pct', ...
    'Observed_CV_Flow_pct', ...
    'Observed_DeltaP_Pa', ...
    'Predicted_DeltaP_Pa', ...
    'Observed_MD_pct', ...
    'Predicted_MD_pct'});

% Pressure-drop errors
ConfirmationDetail.DeltaP_Error_Pa = ...
    ConfirmationDetail.Predicted_DeltaP_Pa - ...
    ConfirmationDetail.Observed_DeltaP_Pa;

ConfirmationDetail.DeltaP_Absolute_Error_Pa = ...
    abs(ConfirmationDetail.DeltaP_Error_Pa);

ConfirmationDetail.DeltaP_Relative_Error_pct = ...
    100 .* ConfirmationDetail.DeltaP_Absolute_Error_Pa ./ ...
    abs(ConfirmationDetail.Observed_DeltaP_Pa);

% Maximum-deviation errors (percentage-point scale)
ConfirmationDetail.MD_Error_pp = ...
    ConfirmationDetail.Predicted_MD_pct - ...
    ConfirmationDetail.Observed_MD_pct;

ConfirmationDetail.MD_Absolute_Error_pp = ...
    abs(ConfirmationDetail.MD_Error_pp);

ConfirmationDetail.MD_Relative_Error_pct = ...
    100 .* ConfirmationDetail.MD_Absolute_Error_pp ./ ...
    abs(ConfirmationDetail.Observed_MD_pct);

%% Summary metrics
dpObs = ConfirmationDetail.Observed_DeltaP_Pa;
dpPred = ConfirmationDetail.Predicted_DeltaP_Pa;

mdObsPct = ConfirmationDetail.Observed_MD_pct;
mdPredPct = ConfirmationDetail.Predicted_MD_pct;

dpRMSE = sqrt(mean((dpPred - dpObs).^2));
dpMAE = mean(abs(dpPred - dpObs));
dpMAPE = mean(100 .* abs(dpPred - dpObs) ./ abs(dpObs));
dpMaxAPE = max(100 .* abs(dpPred - dpObs) ./ abs(dpObs));
dpR2 = pooledR2(dpObs, dpPred);

mdRMSEpp = sqrt(mean((mdPredPct - mdObsPct).^2));
mdMAEpp = mean(abs(mdPredPct - mdObsPct));
mdMAPE = mean(100 .* abs(mdPredPct - mdObsPct) ./ abs(mdObsPct));
mdMaxAPE = max(100 .* abs(mdPredPct - mdObsPct) ./ abs(mdObsPct));
mdR2 = pooledR2(mdObsPct, mdPredPct);

ConfirmationSummary = table( ...
    ["Pressure drop"; "Maximum flow deviation"], ...
    ["Additive RSM"; "GPR"], ...
    ["Pa"; "percentage points"], ...
    [dpRMSE; mdRMSEpp], ...
    [dpMAE; mdMAEpp], ...
    [dpMAPE; mdMAPE], ...
    [dpMaxAPE; mdMaxAPE], ...
    [dpR2; mdR2], ...
    'VariableNames', { ...
    'Target', ...
    'Frozen_Model', ...
    'Error_Unit', ...
    'RMSE', ...
    'MAE', ...
    'MAPE_pct', ...
    'Max_Absolute_Percentage_Error_pct', ...
    'R2'});

%% CFD quality-control summary
CFDQualitySummary = table( ...
    max(abs(C.Mass_Balance_Error_pct)), ...
    mean(abs(C.Mass_Balance_Error_pct)), ...
    min(C.Observed_CV_Flow_pct), ...
    max(C.Observed_CV_Flow_pct), ...
    min(C.Observed_MD_pct), ...
    max(C.Observed_MD_pct), ...
    'VariableNames', { ...
    'Max_Abs_Mass_Balance_Error_pct', ...
    'Mean_Abs_Mass_Balance_Error_pct', ...
    'Min_CV_Flow_pct', ...
    'Max_CV_Flow_pct', ...
    'Min_MD_pct', ...
    'Max_MD_pct'});

%% Save tables
detailFile = fullfile(resultsDir, 'cfd_confirmation_detail.csv');
summaryFile = fullfile(resultsDir, 'cfd_confirmation_summary.csv');
qualityFile = fullfile(resultsDir, 'cfd_confirmation_quality.csv');
matFile = fullfile(resultsDir, 'cfd_confirmation_results.mat');

writetable(ConfirmationDetail, detailFile);
writetable(ConfirmationSummary, summaryFile);
writetable(CFDQualitySummary, qualityFile);

save(matFile, ...
    'ConfirmationDetail', ...
    'ConfirmationSummary', ...
    'CFDQualitySummary');

%% Publication-quality confirmation figure
figure('Color', 'w', ...
    'Units', 'centimeters', ...
    'Position', [2 2 17.5 8.5]);

tl = tiledlayout(1, 2, ...
    'Padding', 'compact', ...
    'TileSpacing', 'compact');

% (a) Pressure drop
ax1 = nexttile;
scatter(ax1, dpObs, dpPred, 70, C.D_collector_mm, ...
    'filled', 'MarkerEdgeColor', 'k', 'LineWidth', 0.7);
hold(ax1, 'on');

dpLim = [min([dpObs; dpPred]), max([dpObs; dpPred])];
dpPad = 0.05 * max(diff(dpLim), eps);
dpLim = [dpLim(1)-dpPad, dpLim(2)+dpPad];

plot(ax1, dpLim, dpLim, 'k--', 'LineWidth', 1.1);
xlim(ax1, dpLim);
ylim(ax1, dpLim);
axis(ax1, 'square');
grid(ax1, 'on');
box(ax1, 'on');

xlabel(ax1, 'CFD \DeltaP (Pa)');
ylabel(ax1, 'Frozen-model \DeltaP (Pa)');
title(ax1, '(a) Pressure-drop confirmation');

text(ax1, 0.04, 0.96, ...
    sprintf('RMSE = %.2f Pa\nMAE = %.2f Pa\nMAPE = %.2f%%', ...
    dpRMSE, dpMAE, dpMAPE), ...
    'Units', 'normalized', ...
    'HorizontalAlignment', 'left', ...
    'VerticalAlignment', 'top', ...
    'BackgroundColor', 'w', ...
    'Margin', 3);

% (b) Maximum flow deviation
ax2 = nexttile;
scatter(ax2, mdObsPct, mdPredPct, 70, C.D_collector_mm, ...
    'filled', 'MarkerEdgeColor', 'k', 'LineWidth', 0.7);
hold(ax2, 'on');

mdLim = [min([mdObsPct; mdPredPct]), max([mdObsPct; mdPredPct])];
mdPad = 0.08 * max(diff(mdLim), eps);
mdLim = [max(0, mdLim(1)-mdPad), mdLim(2)+mdPad];

plot(ax2, mdLim, mdLim, 'k--', 'LineWidth', 1.1);
xlim(ax2, mdLim);
ylim(ax2, mdLim);
axis(ax2, 'square');
grid(ax2, 'on');
box(ax2, 'on');

xlabel(ax2, 'CFD maximum deviation (%)');
ylabel(ax2, 'Frozen-model maximum deviation (%)');
title(ax2, '(b) Flow-distribution confirmation');

text(ax2, 0.04, 0.96, ...
    sprintf('RMSE = %.3f pp\nMAE = %.3f pp\nMAPE = %.2f%%', ...
    mdRMSEpp, mdMAEpp, mdMAPE), ...
    'Units', 'normalized', ...
    'HorizontalAlignment', 'left', ...
    'VerticalAlignment', 'top', ...
    'BackgroundColor', 'w', ...
    'Margin', 3);

% Common formatting
set([ax1 ax2], ...
    'FontName', 'Times New Roman', ...
    'FontSize', 10, ...
    'LineWidth', 0.9, ...
    'TickDir', 'out');

colormap(gcf, parula);
cb = colorbar(ax2, 'eastoutside');
cb.Label.String = 'D_c (mm)';
caxis(ax1, [19.5 20.5]);
caxis(ax2, [19.5 20.5]);

pngFile = fullfile(resultsDir, 'cfd_confirmation.png');
pdfFile = fullfile(resultsDir, 'cfd_confirmation.pdf');
figFile = fullfile(resultsDir, 'cfd_confirmation.fig');

exportgraphics(gcf, pngFile, 'Resolution', 600);
exportgraphics(gcf, pdfFile, 'ContentType', 'vector');
savefig(gcf, figFile);

%% Display results
fprintf('\nCFD confirmation detail:\n');
disp(ConfirmationDetail(:, { ...
    'Case_ID', ...
    'Observed_DeltaP_Pa', ...
    'Predicted_DeltaP_Pa', ...
    'DeltaP_Relative_Error_pct', ...
    'Observed_MD_pct', ...
    'Predicted_MD_pct', ...
    'MD_Absolute_Error_pp'}));

fprintf('\nProspective CFD confirmation summary:\n');
disp(ConfirmationSummary);

fprintf('\nCFD quality control:\n');
disp(CFDQualitySummary);

fprintf('\nSaved files:\n');
fprintf('  %s\n', detailFile);
fprintf('  %s\n', summaryFile);
fprintf('  %s\n', qualityFile);
fprintf('  %s\n', matFile);
fprintf('  %s\n', pngFile);
fprintf('  %s\n', pdfFile);
fprintf('  %s\n', figFile);

fprintf(['\nIMPORTANT: These are prospective confirmation metrics. ' ...
    'Do not replace them with refitted-model metrics.\n']);

%% Local function
function r2 = pooledR2(y, yHat)
valid = isfinite(y) & isfinite(yHat);
y = y(valid);
yHat = yHat(valid);

if numel(y) < 3
    r2 = NaN;
    return;
end

den = sum((y - mean(y)).^2);
if den <= eps
    r2 = NaN;
else
    r2 = 1 - sum((y - yHat).^2) ./ den;
end
end
