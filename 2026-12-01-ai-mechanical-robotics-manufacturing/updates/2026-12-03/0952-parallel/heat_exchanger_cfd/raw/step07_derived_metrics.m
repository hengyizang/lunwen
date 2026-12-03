fprintf('\n[6/6] Turetilmis hidrolik ve akis dagilimi metrikleri hesaplaniyor...\n');

if ~exist('projectDir', 'var')
    projectDir = fileparts(mfilename('fullpath'));
end
if ~exist('resultsDir', 'var')
    resultsDir = fullfile(projectDir, 'matlab_results');
end
if ~exist(resultsDir, 'dir')
    mkdir(resultsDir);
end
if ~exist('PilotData', 'var')
    dataFile = fullfile(resultsDir, 'pilot_data_with_folds.mat');
    if ~isfile(dataFile)
        error(['pilot_data_with_folds.mat bulunamadi. Once step01_import_and_qc.m ' ...
            've step02_grouped_cv_split.m dosyalarini calistirin.']);
    end
    load(dataFile, 'PilotData');
end

% Fluent akiskan ozellikleri ve Reynolds referans capi Yasin tarafindan
% dogrulandi. Ana giris borusu tum CFD kosullarinda 17.5 mm sabittir.
rho_kg_m3 = 998.2;
mu_Pa_s = 0.001003;
referenceInletDiameter_mm = 17.5;

nRows = height(PilotData);
outVars = "Mass_Flow_Out" + (1:5) + "_kg_s";

Mean_Outlet_Flow_kg_s = nan(nRows, 1);
CV_Flow_Recalc = nan(nRows, 1);
Max_Deviation = nan(nRows, 1);
Flow_Range_Index = nan(nRows, 1);
Mass_Balance_Error_Recalc = nan(nRows, 1);

for i = 1:nRows
    nOut = PilotData.N_outlets(i);
    vals = nan(1, nOut);
    for j = 1:nOut
        vals(j) = PilotData{i, outVars(j)};
    end
    vals = vals(isfinite(vals));

    if numel(vals) ~= nOut || nOut < 2
        continue;
    end

    inletFlow = PilotData.Mass_Flow_In_kg_s(i);
    idealOutletFlow = inletFlow / nOut;
    meanOutletFlow = mean(vals);

    Mean_Outlet_Flow_kg_s(i) = meanOutletFlow;
    CV_Flow_Recalc(i) = std(vals, 1) / meanOutletFlow;
    Max_Deviation(i) = max(abs(vals - idealOutletFlow)) / idealOutletFlow;
    Flow_Range_Index(i) = (max(vals) - min(vals)) / idealOutletFlow;
    Mass_Balance_Error_Recalc(i) = (sum(vals) - inletFlow) / inletFlow;
end

PilotDerived = PilotData;
PilotDerived.Mean_Outlet_Flow_kg_s = Mean_Outlet_Flow_kg_s;
PilotDerived.CV_Flow_Recalc = CV_Flow_Recalc;
PilotDerived.Max_Deviation = Max_Deviation;
PilotDerived.Flow_Range_Index = Flow_Range_Index;
PilotDerived.Mass_Balance_Error_Recalc = Mass_Balance_Error_Recalc;

% Boyutsuz geometri oranlari
PilotDerived.A_over_Dc = PilotDerived.A_mm ./ PilotDerived.D_collector_mm;
PilotDerived.Din_over_Dc = PilotDerived.D_in_mm ./ PilotDerived.D_collector_mm;
PilotDerived.A_over_Din = PilotDerived.A_mm ./ PilotDerived.D_in_mm;
PilotDerived.L_over_Dc = PilotDerived.L_mm ./ PilotDerived.D_collector_mm;

% Akiskan ozelliklerinden bagimsiz hidrolik direnç gostergesi
PilotDerived.Hydraulic_Resistance = PilotDerived.DeltaP_Pa ./ ...
    (PilotDerived.Mass_Flow_In_kg_s .^ 2);

% Re ve K, yerel tasarim capindan (D_in_mm) farkli olarak tum kosullarda
% sabit tutulan 17.5 mm ana giris borusu capina gore hesaplanir.
PilotDerived.Reynolds_Reference_Diameter_mm = ...
    repmat(referenceInletDiameter_mm, nRows, 1);
PilotDerived.Inlet_Velocity_m_s = nan(nRows, 1);
PilotDerived.Reynolds_Number = nan(nRows, 1);
PilotDerived.Loss_Coefficient_K = nan(nRows, 1);

fluidPropertiesConfirmed = isfinite(rho_kg_m3) && rho_kg_m3 > 0 && ...
    isfinite(mu_Pa_s) && mu_Pa_s > 0 && ...
    isfinite(referenceInletDiameter_mm) && referenceInletDiameter_mm > 0;

if fluidPropertiesConfirmed
    inletDiameter_m = referenceInletDiameter_mm / 1000;
    inletArea_m2 = pi * inletDiameter_m^2 / 4;
    inletVelocity = PilotDerived.Mass_Flow_In_kg_s ./ ...
        (rho_kg_m3 .* inletArea_m2);

    PilotDerived.Inlet_Velocity_m_s = inletVelocity;
    PilotDerived.Reynolds_Number = rho_kg_m3 .* inletVelocity .* ...
        inletDiameter_m ./ mu_Pa_s;
    PilotDerived.Loss_Coefficient_K = PilotDerived.DeltaP_Pa ./ ...
        (0.5 .* rho_kg_m3 .* inletVelocity.^2);
else
    fprintf(['Reynolds sayisi ve K hesaplanmadi: rho ve mu degerleri henuz ' ...
        'dogrulanmadi. Diger metrikler tamamlandi.\n']);
end

metricNames = ["CV_Flow_Recalc"; "Max_Deviation"; "Flow_Range_Index"; ...
    "A_over_Dc"; "Din_over_Dc"; "A_over_Din"; "L_over_Dc"; ...
    "Hydraulic_Resistance"; "Reynolds_Number"; "Loss_Coefficient_K"];
metricUnits = ["dimensionless"; "dimensionless"; "dimensionless"; ...
    "dimensionless"; "dimensionless"; "dimensionless"; "dimensionless"; ...
    "Pa s^2 kg^-2"; "dimensionless"; "dimensionless"];

nMetrics = numel(metricNames);
minimumValue = nan(nMetrics, 1);
maximumValue = nan(nMetrics, 1);
meanValue = nan(nMetrics, 1);
standardDeviation = nan(nMetrics, 1);
validCount = zeros(nMetrics, 1);

for k = 1:nMetrics
    x = PilotDerived{:, metricNames(k)};
    x = x(isfinite(x));
    validCount(k) = numel(x);
    if isempty(x)
        continue;
    end
    minimumValue(k) = min(x);
    maximumValue(k) = max(x);
    meanValue(k) = mean(x);
    standardDeviation(k) = std(x, 0);
end

DerivedMetricsSummary = table(metricNames, metricUnits, validCount, ...
    minimumValue, maximumValue, meanValue, standardDeviation, ...
    'VariableNames', {'Metric','Unit','ValidCount','Minimum','Maximum', ...
    'Mean','StandardDeviation'});

FluidPropertyStatus = table(rho_kg_m3, mu_Pa_s, ...
    referenceInletDiameter_mm, fluidPropertiesConfirmed, ...
    'VariableNames', {'Density_kg_m3','Dynamic_Viscosity_Pa_s', ...
    'Reynolds_Reference_Diameter_mm','Confirmed'});

cvDifference = abs(PilotDerived.CV_Flow_Recalc - PilotDerived.CV_Flow);
maxCVDifference = max(cvDifference(isfinite(cvDifference)));

writetable(PilotDerived, fullfile(resultsDir, 'derived_metrics_data.csv'));
writetable(DerivedMetricsSummary, ...
    fullfile(resultsDir, 'derived_metrics_summary.csv'));
writetable(FluidPropertyStatus, ...
    fullfile(resultsDir, 'fluid_property_status.csv'));
save(fullfile(resultsDir, 'derived_metrics_data.mat'), 'PilotDerived', ...
    'DerivedMetricsSummary', 'FluidPropertyStatus', 'maxCVDifference');

disp(DerivedMetricsSummary);
fprintf('CV yeniden hesaplama en buyuk mutlak farki: %.3g\n', maxCVDifference);
fprintf('Turetilmis veri: %d kosul, %d benzersiz geometri.\n', ...
    height(PilotDerived), numel(unique(string(PilotDerived.Geometry_ID))));
