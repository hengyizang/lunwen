function info = gfrp_validate_input(X, Y, Trace)
%GFRP_VALIDATE_INPUT Validate the frozen, two-target GFRP data contract.
%   INFO = GFRP_VALIDATE_INPUT(X,Y,TRACE) checks the input/target split,
%   identifiers, geometry, failure modes, and leakage-safe grouped folds.
%   The same contract applies to the 316-row frozen data and to synthetic
%   subsets with at least ten observations. It does not alter any table.
%
%   Required sheets, read as tables: X_inputs, Y_targets, Trace_splits.
%   On success, INFO has n, nGroups, classNames, classCounts, nFolds.

if ~istable(X) || ~istable(Y) || ~istable(Trace)
    error('GFRP:Schema:NotTables', 'X, Y and Trace must be MATLAB tables.');
end
n = height(X);
if n < 10 || height(Y) ~= n || height(Trace) ~= n
    error('GFRP:Schema:RowCount', ...
        'X, Y and Trace need matching row counts, with at least ten rows.');
end

xNames = {'record_id','pgfrp_grade','gfs_stack_code','gfs_layer_count', ...
    't_gfrp_mm','t_gfm_mm','t_ud_mm','t_gfs_mm','d_mm','e_mm','w_mm', ...
    'e_over_d','w_over_d'};
yNames = {'record_id','failure_load_kN','failure_mode', ...
    'gfs_failure','gfm_failure','ud_failure'};
tNames = {'record_id','configuration_id','source_excel_row', ...
    'source_specimen','campaign_id','replicate_in_configuration', ...
    'grouped_cv_fold'};
requireExactColumns(X,xNames,'X_inputs');
requireExactColumns(Y,yNames,'Y_targets');
requireExactColumns(Trace,tNames,'Trace_splits');

idX = requiredText(X.record_id,'X.record_id');
idY = requiredText(Y.record_id,'Y.record_id');
idT = requiredText(Trace.record_id,'Trace.record_id');
if numel(unique(idX)) ~= n
    error('GFRP:Schema:DuplicateID','record_id is duplicated.');
end
if ~isequal(idX,idY) || ~isequal(idX,idT)
    error('GFRP:Schema:IDAlignment', ...
        'Rows in X, Y and Trace must have identically ordered record_id.');
end
requiredText(X.pgfrp_grade,'X.pgfrp_grade');
requiredText(X.gfs_stack_code,'X.gfs_stack_code');
requiredText(Trace.source_specimen,'Trace.source_specimen');
cfg = requiredText(Trace.configuration_id,'Trace.configuration_id');

nonnegative = {'gfs_layer_count','t_gfm_mm','t_ud_mm','t_gfs_mm'};
positive = {'t_gfrp_mm','d_mm','e_mm','w_mm','e_over_d','w_over_d'};
for j = 1:numel(nonnegative)
    v = numericColumn(X.(nonnegative{j}),['X.' nonnegative{j}],n);
    if any(v < 0)
        error('GFRP:Geometry:Nonnegative', ...
            '%s must be nonnegative.',nonnegative{j});
    end
end
for j = 1:numel(positive)
    v = numericColumn(X.(positive{j}),['X.' positive{j}],n);
    if any(v <= 0)
        error('GFRP:Geometry:Positive','%s must be positive.',positive{j});
    end
end
if any(X.w_mm <= X.d_mm)
    error('GFRP:Geometry:Width', 'Plate width w_mm must exceed hole diameter d_mm.');
end
if any(abs(X.gfs_layer_count-round(X.gfs_layer_count)) > 1e-9)
    error('GFRP:Geometry:Layers','gfs_layer_count must be integral.');
end
if any((X.gfs_layer_count==0) ~= (X.t_gfs_mm==0))
    error('GFRP:Geometry:GFSConsistency', ...
        'Zero GFS layers must correspond exactly to zero GFS thickness.');
end
tol = 1e-6;
if any(abs(X.e_over_d-X.e_mm./X.d_mm) > tol) || ...
        any(abs(X.w_over_d-X.w_mm./X.d_mm) > tol)
    error('GFRP:Geometry:Ratios','Dimensionless ratios disagree with e/d or w/d.');
end
if any(abs(X.t_gfrp_mm-X.t_gfm_mm-X.t_ud_mm) > tol)
    error('GFRP:Geometry:Thickness', ...
        't_gfrp_mm must equal t_gfm_mm + t_ud_mm for this frozen dataset.');
end

loads = numericColumn(Y.failure_load_kN,'Y.failure_load_kN',n);
if any(loads <= 0)
    error('GFRP:Target:Load','Failure loads must be strictly positive.');
end
modes = requiredText(Y.failure_mode,'Y.failure_mode');
validModes = arrayfun(@(k) sprintf('Mode %d',k),1:7, ...
    'UniformOutput',false);
if any(~ismember(modes,string(validModes)))
    error('GFRP:Target:Mode','Failure mode must be Mode 1 through Mode 7.');
end
% These are outputs/observations, never model predictors.
for j = 1:3
    c = {'gfs_failure','gfm_failure','ud_failure'};
    requiredText(Y.(c{j}),['Y.' c{j}]);
end

integerPositive = {'source_excel_row','campaign_id', ...
    'replicate_in_configuration','grouped_cv_fold'};
for j = 1:numel(integerPositive)
    v = numericColumn(Trace.(integerPositive{j}), ...
        ['Trace.' integerPositive{j}],n);
    if any(v < 1 | abs(v-round(v)) > 1e-9)
        error('GFRP:Trace:PositiveInteger', ...
            '%s must be a positive integer.',integerPositive{j});
    end
end
if numel(unique(Trace.source_excel_row)) ~= n
    error('GFRP:Trace:DuplicateSource', ...
        'source_excel_row must identify one unique row in the source workbook.');
end
[groups,~,groupIdx] = unique(cfg,'stable');
fold = Trace.grouped_cv_fold;
for j = 1:numel(groups)
    if numel(unique(fold(groupIdx==j))) ~= 1
        error('GFRP:Trace:GroupLeakage', ...
            'A configuration_id occurs in more than one grouped_cv_fold.');
    end
    reps = Trace.replicate_in_configuration(groupIdx==j);
    if numel(unique(reps)) ~= numel(reps)
        error('GFRP:Trace:DuplicateReplicate', ...
            'Replicate numbers repeat within a configuration_id.');
    end
end

info = struct();
info.n = n;
info.nGroups = numel(groups);
info.nFolds = numel(unique(fold));
info.classNames = string(validModes(:));
info.classCounts = zeros(7,1);
for j = 1:7
    info.classCounts(j) = sum(modes==info.classNames(j));
end
end

function requireExactColumns(T,required,sheet)
actual = T.Properties.VariableNames;
if ~isequal(sort(actual),sort(required))
    missing = setdiff(required,actual);
    extra = setdiff(actual,required);
    error('GFRP:Schema:Columns', ...
        '%s has an invalid schema (missing: %s; unexpected: %s).', ...
        sheet,strjoin(missing,', '),strjoin(extra,', '));
end
end

function s = requiredText(v,name)
if ~(isstring(v) || iscellstr(v) || iscategorical(v) || ischar(v) || ...
        (iscell(v) && all(cellfun(@(z) ischar(z) || ...
        (isstring(z) && isscalar(z)) || isnumeric(z),v))))
    error('GFRP:Schema:Text','%s must contain text or numeric codes.',name);
end
s = string(v);
s = s(:);
if any(ismissing(s) | strlength(strtrim(s)) == 0)
    error('GFRP:Schema:MissingText','%s contains a blank or missing value.',name);
end
end

function v = numericColumn(v,name,n)
if ~isnumeric(v) || ~isreal(v) || ~isvector(v) || ...
        numel(v) ~= n || any(~isfinite(v(:)))
    error('GFRP:Schema:Numeric', ...
        '%s must be a finite, real numeric column of length %d.',name,n);
end
v = double(v(:));
end
