function f = gfrp_lmccl_features(X)
%GFRP_LMCCL_FEATURES Predictive, pre-test features of the frozen experiment.
% The three observed layer-failure columns and all trace/split identifiers
% are intentionally never read. Strength and mechanism parameters fitted
% downstream are effective surrogates, not coupon material properties.

if ~istable(X)
    error('LMCCL:InputType', 'X must be a MATLAB table.');
end
required = {'pgfrp_grade','gfs_stack_code','gfs_layer_count', ...
    't_gfrp_mm','t_gfm_mm','t_ud_mm','t_gfs_mm','d_mm','e_mm','w_mm'};
for k = 1:numel(required)
    if ~ismember(required{k}, X.Properties.VariableNames)
        error('LMCCL:MissingColumn', 'X is missing %s.', required{k});
    end
end
n = height(X);
if n < 1
    error('LMCCL:EmptyInput', 'X contains no observations.');
end
numericNames = required(3:end);
for k = 1:numel(numericNames)
    name = numericNames{k};
    value = X.(name);
    if ~isnumeric(value) || ~isreal(value) || ~isvector(value) ...
            || numel(value) ~= n || any(~isfinite(value(:)))
        error('LMCCL:InvalidNumeric', '%s must have one finite real number per row.', name);
    end
    f.(name) = double(value(:));
end
grade = upper(strtrim(string(X.pgfrp_grade)));
if numel(grade) ~= n || any(ismissing(grade)) ...
        || any(~ismember(grade, ["C100B", "C150"]))
    error('LMCCL:Grade', 'Expected C100B or C150 in pgfrp_grade.');
end
f.gradeIndex = 1 + double(grade(:) == "C150");
f.gradeName = grade(:);
f.tp = f.t_ud_mm + f.t_gfm_mm;
if any(f.tp <= 0) || any(abs(f.t_gfrp_mm - f.tp) > 1e-4)
    error('LMCCL:Thickness', 'Require t_gfrp_mm = t_ud_mm + t_gfm_mm > 0.');
end
if any(f.d_mm <= 0) || any(f.e_mm <= f.d_mm/2) || any(f.w_mm <= f.d_mm)
    error('LMCCL:Geometry', 'Geometry requires d>0, e>d/2 and w>d.');
end
if any(f.t_gfs_mm < 0) || any(f.gfs_layer_count < 0) ...
        || any(f.gfs_layer_count ~= floor(f.gfs_layer_count))
    error('LMCCL:Layers', 'GFS thickness and integer layer count must be nonnegative.');
end
stack = strtrim(string(X.gfs_stack_code));
if numel(stack) ~= n || any(ismissing(stack))
    error('LMCCL:Stack', 'gfs_stack_code must have a value in every row.');
end
f.q = zeros(n,3);  % columns: 0/90, CSM, +/-45
for i = 1:n
    s = char(stack(i));
    switch s
        case '0'
            q = [0,0,0];
        case {'0/90','[(0°/90°)]3'}
            q = [1,0,0];
        case {'CSM','[CSM]3'}
            q = [0,1,0];
        case {'±45','[±45°]3'}
            q = [0,0,1];
        case 'CSM/±45°/CSM'
            q = [0,2/3,1/3];
        case 'CSM/(0°/90°)/CSM'
            q = [1/3,2/3,0];
        case '±45°/(0°/90°)/±45°'
            q = [1/3,0,2/3];
        case '±45°/CSM/±45°'
            q = [0,1/3,2/3];
        case '(0°/90°)/CSM/(0°/90°)'
            q = [2/3,1/3,0];
        case '(0°/90°)/±45°/(0°/90°)'
            q = [2/3,0,1/3];
        otherwise
            error('LMCCL:UnknownStack', ...
                'Unknown GFS stack code at X row %d: %s. Add a reviewed composition mapping.', i, s);
    end
    f.q(i,:) = q;
end
control = f.gfs_layer_count == 0;
if any(control ~= (f.t_gfs_mm == 0)) || any(control ~= all(f.q == 0,2))
    error('LMCCL:StackThickness', ...
        'GFS count, thickness and stack code disagree for one or more observations.');
end
f.alpha = f.e_mm ./ f.d_mm;
f.beta = f.w_mm ./ f.d_mm;
f.area = [f.d_mm, 2*(f.e_mm - f.d_mm/2), f.w_mm - f.d_mm];
if ismember('e_over_d', X.Properties.VariableNames)
    ratio = X.e_over_d;
    if ~isnumeric(ratio) || any(abs(double(ratio(:)) - f.alpha) > 1e-8)
        error('LMCCL:Ratio', 'e_over_d disagrees with e_mm/d_mm.');
    end
end
if ismember('w_over_d', X.Properties.VariableNames)
    ratio = X.w_over_d;
    if ~isnumeric(ratio) || any(abs(double(ratio(:)) - f.beta) > 1e-8)
        error('LMCCL:Ratio', 'w_over_d disagrees with w_mm/d_mm.');
    end
end
f.residualRaw = [f.alpha, f.beta, log1p(f.t_gfs_mm./f.tp), ...
    double(f.gradeIndex == 2), f.q(:,2), f.q(:,3), log(f.d_mm/16)];
f.residualNames = {'e_over_d','w_over_d','log1p_gfs_to_plate', ...
    'is_C150','fraction_CSM','fraction_pm45','log_d_over_16'};
end
