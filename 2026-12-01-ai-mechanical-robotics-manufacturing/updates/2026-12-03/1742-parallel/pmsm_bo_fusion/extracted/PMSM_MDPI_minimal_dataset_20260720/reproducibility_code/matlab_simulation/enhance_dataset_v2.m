function enhance_dataset_v2(variant, in_dir, out_dir)
%ENHANCE_DATASET_V2  Post-process the FROZEN v2-ideal dataset into a realism-
%   enhanced variant, changing ONLY the signal layer. Everything else
%   (motor_params, y, motor_id, disturbance_type) is copied byte-identical, so
%   "ideal vs noise vs harmonic" is a strictly controlled comparison whose only
%   variable is the signal-layer perturbation. The ODE is never re-run.
%
%   variant : 'noise'    -> + voltage measurement noise + 12-bit ADC quantization
%             'harmonic' -> 'noise' PLUS inverter harmonics (5/7/11/13 injected
%                           in abc, Park-transformed to dq -> land at 6th/12th)
%   in_dir  : folder with the frozen v2-ideal *.mat (default matlab_data_v2)
%   out_dir : output folder (default matlab_data_v2_<variant>)
%
%   Pipeline order mirrors a real acquisition chain:
%       clean u,i  ->  (+ harmonics on u, if variant='harmonic')
%                  ->  (+ Gaussian measurement noise on u,i)
%                  ->  (12-bit quantization on u,i)
%   omega_e is left untouched (encoder is high-precision; quantizing it has no
%   physical basis and could hurt identifiability).
%
%   Reproducible: per-window randomness is seeded from a fixed base + global
%   window index, so re-running yields identical output.

    if nargin < 1 || isempty(variant), variant = 'noise'; end
    if nargin < 2 || isempty(in_dir),  in_dir  = 'matlab_data_v2'; end
    if nargin < 3 || isempty(out_dir), out_dir = ['matlab_data_v2_' variant]; end
    assert(any(strcmp(variant, {'noise','harmonic'})), 'variant must be noise|harmonic');
    if ~exist(out_dir, 'dir'), mkdir(out_dir); end

    C  = constants();
    Ub = C.U_base;  Ib = C.I_base;  Wb = C.omega_base;
    DT = C.DT;

    % --- enhancement parameters (documented; reported in paper) ---
    E.sigma_u_frac = 0.005;     % voltage meas noise: 0.5% of full-scale (=0.25 V)
    E.adc_bits     = 12;        % 12-bit ADC on u,i
    E.adc_u_fs     = Ub;        % ADC full-scale +/- 50 V (u peaks ~0.53 pu)
    E.adc_i_fs     = 5 * Ib;    % ADC full-scale +/- 50 A = 5*I_base; MUST cover the
                                % real current swing (up to ~4.4 pu in the ext bucket).
                                % Clamping at +/-I_base decapitates i_d and destroys the
                                % L_d column of the integral-LS design matrix.
    E.harm_n       = [5 7 11 13];
    E.harm_frac    = [0.05 0.04 0.03 0.02];   % of per-window fundamental, decreasing
    E.add_harmonic = strcmp(variant, 'harmonic');

    names  = {'train_v2','val_v2','test_id_v2','test_ood_mid_v2', ...
              'test_ood_far_v2','test_ood_xtm_v2','test_ood_ext_v2'};
    base_seed = 770000;   % enhancement-layer seed base (independent of generation seeds)

    fprintf('==== enhance_dataset_v2 variant=%s : %s -> %s ====\n', variant, in_dir, out_dir);
    gwin = 0;   % global window counter for reproducible per-window seeding
    for k = 1:numel(names)
        f_in = fullfile(in_dir, [names{k} '.mat']);
        if ~exist(f_in, 'file'), fprintf('  [skip] %s not found\n', f_in); continue; end
        S = load(f_in);                 % X_ref,X_diag,y,motor_params,disturbance_type,motor_id
        N = size(S.X_ref, 1);
        fprintf('  %s: N=%d ... ', names{k}, N);

        S.X_ref  = enhance_block(S.X_ref,  E, Ub, Ib, Wb, DT, base_seed, gwin);
        S.X_diag = enhance_block(S.X_diag, E, Ub, Ib, Wb, DT, base_seed + 5000000, gwin);
        gwin = gwin + N;

        X_ref=S.X_ref; X_diag=S.X_diag; y=S.y; motor_params=S.motor_params;
        disturbance_type=S.disturbance_type; motor_id=S.motor_id;
        f_out = fullfile(out_dir, [names{k} '.mat']);
        % match generation format; real MATLAB writes -v7.3, Octave falls back to -v7
        try
            save('-v7.3', f_out, 'X_ref','X_diag','y','motor_params','disturbance_type','motor_id');
        catch
            save('-v7',   f_out, 'X_ref','X_diag','y','motor_params','disturbance_type','motor_id');
        end
        fprintf('saved %s\n', f_out);
    end
    fprintf('==== done (%s) ====\n', variant);
end


function Xout = enhance_block(X, E, Ub, Ib, Wb, DT, seed_base, gwin0)
%ENHANCE_BLOCK  Apply signal-layer enhancement to an (N,300,5) per-unit block.
    [N, T, ~] = size(X);
    Xout = X;
    for i = 1:N
        rs = RandStream('mt19937ar', 'Seed', seed_base + gwin0 + i);
        u_d = double(X(i,:,1))' * Ub;     % -> physical V
        u_q = double(X(i,:,2))' * Ub;
        i_d = double(X(i,:,3))' * Ib;     % -> physical A
        i_q = double(X(i,:,4))' * Ib;
        w_e = double(X(i,:,5))' * Wb;     % physical rad/s (untouched)

        % --- (a) inverter harmonics on the voltages (variant='harmonic') ---
        if E.add_harmonic
            [du_d, du_q] = inverter_harmonics(u_d, u_q, w_e, DT, E, rs);
            u_d = u_d + du_d;
            u_q = u_q + du_q;
        end

        % --- (b) Gaussian voltage measurement noise (on top of existing jitter) ---
        sigma_u = E.sigma_u_frac * Ub;
        u_d = u_d + sigma_u * randn(rs, T, 1);
        u_q = u_q + sigma_u * randn(rs, T, 1);
        % (current already carries 0.003pu noise from generation; enhancement adds
        %  the SAME extra measurement noise level for symmetry of the acquisition chain)
        sigma_i = E.sigma_u_frac * Ib;
        i_d = i_d + sigma_i * randn(rs, T, 1);
        i_q = i_q + sigma_i * randn(rs, T, 1);

        % --- (c) 12-bit ADC quantization on u,i (omega_e NOT quantized) ---
        u_d = quantize(u_d, E.adc_u_fs, E.adc_bits);
        u_q = quantize(u_q, E.adc_u_fs, E.adc_bits);
        i_d = quantize(i_d, E.adc_i_fs, E.adc_bits);
        i_q = quantize(i_q, E.adc_i_fs, E.adc_bits);

        % back to per-unit, store
        Xout(i,:,1) = u_d / Ub;
        Xout(i,:,2) = u_q / Ub;
        Xout(i,:,3) = i_d / Ib;
        Xout(i,:,4) = i_q / Ib;
        % channel 5 (omega_e) unchanged
    end
end


function [du_d, du_q] = inverter_harmonics(u_d, u_q, w_e, DT, E, rs)
%INVERTER_HARMONICS  Build 5/7/11/13 harmonics in the abc (stationary) frame
%   from this window's electrical angle, Park-transform to dq. 5/11 are modeled
%   as negative-sequence (-> 6k-?), 7/13 positive-sequence; together they land
%   at the 6th and 12th dq harmonics, as real PWM drives do. Amplitudes are a
%   fraction of THIS window's fundamental magnitude (so low-voltage operating
%   points get proportionally small harmonics, not a fixed 50 V slug).
    T = numel(u_d);
    t = (0:T-1)' * DT;
    theta = cumsum(w_e) * DT;            % electrical angle from instantaneous w_e (handles ramps)

    Uf = sqrt(mean(u_d.^2 + u_q.^2));    % per-window fundamental magnitude scale
    Uf = max(Uf, 1.0);                    % floor to avoid zero-amplitude pathologies
    p1 = 2*pi/3; p2 = 4*pi/3;

    ua = zeros(T,1); ub = zeros(T,1); uc = zeros(T,1);
    for j = 1:numel(E.harm_n)
        n  = E.harm_n(j);
        An = E.harm_frac(j) * Uf;
        ph = 2*pi*rand(rs);              % random but reproducible per-window phase
        if mod(n,6) == 5                 % 5,11 -> negative sequence
            ua = ua + An*cos(n*theta + ph);
            ub = ub + An*cos(n*theta + ph - p2);
            uc = uc + An*cos(n*theta + ph - p1);
        else                             % 7,13 -> positive sequence
            ua = ua + An*cos(n*theta + ph);
            ub = ub + An*cos(n*theta + ph - p1);
            uc = uc + An*cos(n*theta + ph - p2);
        end
    end
    % amplitude-invariant Park transform to dq at theta
    du_d = 2/3*( ua.*cos(theta) + ub.*cos(theta-p1) + uc.*cos(theta-p2) );
    du_q = 2/3*(-ua.*sin(theta) - ub.*sin(theta-p1) - uc.*sin(theta-p2) );
end


function q = quantize(x, fs, bits)
%QUANTIZE  Mid-tread uniform quantizer, full-scale +/- fs, given bit depth.
    levels = 2^bits;
    step   = (2*fs) / levels;
    q = round(x / step) * step;
    q = min(max(q, -fs), fs - step);   % clamp to representable range
end
