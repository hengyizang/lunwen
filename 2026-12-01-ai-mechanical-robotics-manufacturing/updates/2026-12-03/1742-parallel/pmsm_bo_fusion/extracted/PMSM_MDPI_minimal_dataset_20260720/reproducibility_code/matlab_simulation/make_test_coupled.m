function make_test_coupled(scale)
%MAKE_TEST_COUPLED  Generate the coupled-fault test split (both eps in
%   [0.2,0.5]) and save to matlab_data_v2/test_coupled_v2.mat, alongside the
%   existing v2 splits. Does NOT touch any other file. Verifies with the
%   standard verify_dataset_v2 (heavy-fault-ratio check will read ~1.0 and warn,
%   which is expected for an all-heavy-coupled split and is non-fatal).
%
%   Usage:  make_test_coupled            % full (100 motors = 500 windows)
%           make_test_coupled('sanity')  % small (20 motors = 100 windows)

    if nargin < 1 || isempty(scale), scale = 'full'; end
    switch lower(scale)
        case 'sanity', n_motor = 20;
        case 'full',   n_motor = 100;
        otherwise, error('scale must be full|sanity');
    end

    outdir = fullfile(pwd, 'matlab_data_v2');
    if ~exist(outdir,'dir'), mkdir(outdir); end

    diary(fullfile(outdir, 'verify_log_test_coupled.txt')); diary on;
    fprintf('==== make_test_coupled (%s) ====\n', scale);
    data = generate_test_coupled(n_motor, 0.10, 8008);
    verify_coupled(data, n_motor);

    X_ref=data.X_ref; X_diag=data.X_diag; y=data.y; motor_params=data.motor_params;
    disturbance_type=data.disturbance_type; motor_id=data.motor_id;
    f = fullfile(outdir, 'test_coupled_v2.mat');
    try
        save('-v7.3', f, 'X_ref','X_diag','y','motor_params','disturbance_type','motor_id');
    catch
        save('-v7',   f, 'X_ref','X_diag','y','motor_params','disturbance_type','motor_id');
    end
    fprintf('  saved %s\n', f);
    fprintf('==== test_coupled done ====\n');
    diary off;
end
