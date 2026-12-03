function resultDir = RUN_LMCCL(mode, outputRoot)
%RUN_LMCCL Fit and evaluate calibrated LMCCL using the archived grouped folds.
%   From the extracted dataset root, run:
%       addpath('matlab')
%       out = RUN_LMCCL();              % full LMCCL only, including SHAP
%       out = RUN_LMCCL('benchmark');   % full study: LMCCL + 9 comparators
%       out = RUN_LMCCL('smoke');       % reduced, not for scientific reporting
%   Optional second argument: writable output parent (default: outputs/).
%   All modes read the distributed frozen XLSX, with its original file hash.

    if nargin < 1 || isempty(mode), mode = 'primary'; end
    mode = validatestring(mode, {'primary','benchmark','smoke'}, mfilename, 'mode', 1);
    matlabDir = fileparts(mfilename('fullpath'));
    releaseDir = fileparts(matlabDir);
    engineDir = fullfile(matlabDir, 'engine');
    inputFile = fullfile(releaseDir, 'data', 'processed', 'GFRP_frozen.xlsx');
    if nargin < 2 || isempty(outputRoot)
        outputRoot = fullfile(releaseDir, 'outputs');
    end
    if ~(ischar(outputRoot) && isrow(outputRoot) || ...
            isstring(outputRoot) && isscalar(outputRoot) && ~ismissing(outputRoot))
        error('LMCCL:OutputRoot', 'The output parent must be a path.');
    end
    outputRoot = char(outputRoot);
    if ~isfile(inputFile)
        error('LMCCL:MissingFrozen', ...
            'Frozen workbook not found: %s. Extract the entire dataset first.', inputFile);
    end
    if ~usejava('jvm')
        error('LMCCL:HashRequiresJVM', ...
            'Start MATLAB with its JVM enabled: the original driver verifies the XLSX SHA-256.');
    end
    previousPath = path;
    restorePath = onCleanup(@() path(previousPath)); %#ok<NASGU>
    addpath(engineDir, fullfile(engineDir, 'package'), '-begin');
    if ~strcmp(which('RUN_ALL'), fullfile(engineDir, 'RUN_ALL.m')) || ...
            ~strcmp(which('gfrp_model_specs'), fullfile(engineDir, 'package', 'gfrp_model_specs.m'))
        error('LMCCL:PathConflict', ...
            'Another copy of the model shadows this release. Start from the extracted dataset root.');
    end

    older = {'LMCCL_V3','LMCCL_V2','LMCCL_Legacy'};
    comparators = {'CapacityOnly','Ridge','KernelRBF','KNN','MeanPrior', ...
        'RandomForest','SVM_ECOC','GaussianProcess_ECOC','BoostedTrees'};
    isBenchmark = strcmp(mode,'benchmark');
    isSmoke = strcmp(mode,'smoke');
    opts = struct();
    opts.quick = isSmoke;
    opts.includeToolbox = isBenchmark;
    opts.bootstrapN = 2000;
    opts.makeFigures = isBenchmark;
    opts.innerFolds = 3;
    opts.requireFrozen = true;
    opts.computeShap = ~isSmoke;
    opts.saveOuterModels = isBenchmark;
    opts.shapModel = 'LMCCL';
    opts.shapBackgroundN = 64;
    opts.shapMaxBatchRows = 20000;
    opts.calibrateComparators = true;
    opts.calibrationOptions = struct('folds',3,'selectionFolds',3,'nestedSelection',true);

    if isBenchmark
        opts.disabledModels = older;
        specs = gfrp_model_specs(true);
        active = {specs.name};
        active = active(~ismember(active,older));
        expected = [{'LMCCL'}, comparators];
        if ~isequal(active, expected)
            missing = setdiff(expected, active, 'stable');
            error('LMCCL:IncompleteBenchmark', ...
                ['The ten-model benchmark requires Statistics and Machine Learning Toolbox. ' ...
                 'Models missing or out of order. Missing: %s. ' ...
                 'To run only the proposed model, use RUN_LMCCL(''primary'').'], ...
                 strjoin(missing, ', '));
        end
    else
        opts.disabledModels = [older, comparators];
    end
    if isSmoke
        opts.innerFolds = 2;
        opts.bootstrapN = 40;
        opts.calibrationOptions = struct('folds',2,'selectionFolds',2,'nestedSelection',true);
        fprintf('SMOKE: reduced candidate search. Do not report these scores.\n');
    end
    resultDir = RUN_ALL(inputFile, outputRoot, opts);
end
