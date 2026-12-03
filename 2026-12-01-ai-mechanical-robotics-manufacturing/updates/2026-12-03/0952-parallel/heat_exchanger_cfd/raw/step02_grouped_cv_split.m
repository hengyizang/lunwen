fprintf('\n[2/5] Leave-one-geometry-out çapraz doğrulama hazırlanıyor...\n');

if ~exist('resultsDir', 'var')
    projectDir = fileparts(mfilename('fullpath'));
    resultsDir = fullfile(projectDir, 'matlab_results');
end
if ~exist('PilotData', 'var')
    load(fullfile(resultsDir, 'pilot_clean_data.mat'), 'PilotData');
end

geometryIds = unique(string(PilotData.Geometry_ID), 'stable');
nFolds = numel(geometryIds);
foldByGeometry = (1:nFolds)';

geometryFold = table(geometryIds, foldByGeometry, ...
    'VariableNames', {'Geometry_ID', 'CVFold'});
[isFound, location] = ismember(string(PilotData.Geometry_ID), geometryFold.Geometry_ID);
assert(all(isFound), 'Bazı Geometry_ID değerleri fold tablosuna eşleşmedi.');
PilotData.CVFold = geometryFold.CVFold(location);

for fold = 1:nFolds
    testRows = PilotData.CVFold == fold;
    trainGeometries = unique(string(PilotData.Geometry_ID(~testRows)));
    testGeometries = unique(string(PilotData.Geometry_ID(testRows)));
    assert(isempty(intersect(trainGeometries, testGeometries)), ...
        'Veri sızıntısı: aynı geometri eğitim ve testte bulundu.');
end

writetable(geometryFold, fullfile(resultsDir, 'geometry_folds.csv'));
writetable(PilotData, fullfile(resultsDir, 'pilot_data_with_folds.csv'));
save(fullfile(resultsDir, 'pilot_data_with_folds.mat'), 'PilotData', 'geometryFold', 'nFolds');

foldSummary = table((1:nFolds)', accumarray(PilotData.CVFold, 1, [nFolds, 1]), ...
    'VariableNames', {'CVFold','TestSatirSayisi'});
disp(foldSummary);fprintf('LOGO-CV: %d fold; her fold bir geometriyi ve ona ait tüm debileri testte tutar.\n', nFolds);
