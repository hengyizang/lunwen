function main_v2_full(factor_mode, scale)
%MAIN_V2_FULL  Generate the v2-full non-ideal dataset variant(s).
%   Adds structural non-ideal factors (saturation / cross-coupling / iron loss)
%   on top of the v2 skeleton, via simulate_window_full. Produces a SEPARATE
%   directory; never touches matlab_data_v2 / _noise / _harmonic.
%
%   factor_mode (which structural factors are ON; signal-layer noise/harmonic
%   are added afterwards by enhance_dataset_v2 if desired):
%     'sat'    -> saturation only   (k_d=k_q=0.2)        -> matlab_data_v2_full_sat/
%     'satlo'  -> light saturation  (k_d=k_q=0.1)        -> matlab_data_v2_full_satlo/
%     'cross'  -> cross-coupling only (L_dq=8% L_d)      -> matlab_data_v2_full_cross/
%     'iron'   -> iron loss only    (R_c ~ 2% loss)      -> matlab_data_v2_full_iron/
%     'full'   -> all three on (k=0.2, L_dq=8%, iron 2%) -> matlab_data_v2_full/
%     'mild'   -> cross-coupling + iron loss, NO saturation -> matlab_data_v2_full_mild/
%                 (the 'compromise' robustness variant: adds real non-ideal
%                  factors that do NOT break the integral-LS constant-parameter
%                  assumption; this is the one expected to stay robust)
%   scale: 'sanity' (small) or 'full' (default, paper-scale)
%
%   Usage:  main_v2_full('full')          % all-on, paper scale
%           main_v2_full('sat','sanity')  % saturation-only quick check
%           main_v2_full('all')           % loops sat/cross/iron/full (ablation set)

    if nargin < 1 || isempty(factor_mode), factor_mode = 'full'; end
    if nargin < 2 || isempty(scale),       scale = 'full'; end

    if strcmp(factor_mode, 'all')
        for fm = {'sat','cross','iron','full'}
            main_v2_full(fm{1}, scale);
        end
        return;
    end

    C = constants(); MN = C.MOTOR_NOMINAL;
    opts = factor_opts(factor_mode, MN);
    out_dir = ['matlab_data_v2_full' suffix(factor_mode)];
    if ~exist(out_dir,'dir'), mkdir(out_dir); end

    names  = {'train_v2','val_v2','test_id_v2','test_ood_mid_v2', ...
              'test_ood_far_v2','test_ood_xtm_v2','test_ood_ext_v2'};
    dmax   = [.10 .10 .10 .20 .30 .40 .50];
    seeds  = [1001 2002 3003 4004 5005 6006 7007];
    if strcmp(scale,'sanity'), nmot = [40 20 20 20 20 20 20];
    else,                      nmot = [600 100 100 100 100 100 100]; end

    diary(fullfile(out_dir, ['gen_log' suffix(factor_mode) '.txt'])); diary on;
    fprintf('==== main_v2_full mode=%s scale=%s -> %s ====\n', factor_mode, scale, out_dir);
    t0 = tic;
    for k = 1:numel(names)
        fprintf('\n---------- %s ----------\n', names{k});
        data = generate_dataset_v2_full(names{k}, nmot(k), dmax(k), seeds(k), opts);
        X_ref=data.X_ref; X_diag=data.X_diag; y=data.y; motor_params=data.motor_params;
        disturbance_type=data.disturbance_type; motor_id=data.motor_id;
        f = fullfile(out_dir, [names{k} '.mat']);
        try
            save('-v7.3', f, 'X_ref','X_diag','y','motor_params','disturbance_type','motor_id');
        catch
            save('-v7',   f, 'X_ref','X_diag','y','motor_params','disturbance_type','motor_id');
        end
        fprintf('  saved %s\n', f);
    end
    fprintf('\n==== done mode=%s in %.1f s ====\n', factor_mode, toc(t0));
    diary off;
end

function opts = factor_opts(mode, MN)
    opts = struct('sat_kd',0,'sat_kq',0,'L_dq',0,'R_c',Inf);
    Rc2 = 50.0^2 / (0.02*200);   % ~2% iron loss at ~200 W rating
    switch mode
        case 'sat',   opts.sat_kd=0.2; opts.sat_kq=0.2;
        case 'satlo', opts.sat_kd=0.1; opts.sat_kq=0.1;
        case 'cross', opts.L_dq=0.08*MN.L_d;
        case 'iron',  opts.R_c=Rc2;
        case 'full',  opts.sat_kd=0.2; opts.sat_kq=0.2; opts.L_dq=0.08*MN.L_d; opts.R_c=Rc2;
        case 'mild',  opts.L_dq=0.08*MN.L_d; opts.R_c=Rc2;   % cross+iron, no saturation
        otherwise, error('unknown factor_mode: %s', mode);
    end
end

function sfx = suffix(mode)
    switch mode
        case 'full', sfx = '';
        otherwise,   sfx = ['_' mode];
    end
end
