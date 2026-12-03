function data = generate_dataset_v2(split_name, n_motor, param_perturbation, base_seed)
%GENERATE_DATASET_V2  Generate one v2 split with motor-level grouping.
%
%   v2 changes vs generate_dataset:
%     1. Motor-level grouping: each motor draws ONE set of params and is used
%        for EXACTLY 5 disturbance windows (motor_id ties them together).
%     2. Five working conditions (adds speed_ramp, load_ramp).
%     3. Disturbance type is assigned by an exact split-level QUOTA
%        (30/20/20/10/20) instead of independent per-window sampling, so the
%        proportions are exact and verify never false-fails on sampling noise.
%        Ratio is 25/20/20/15/20 (speed_step/speed_ramp/load_step/load_ramp/
%        voltage_step) per the v3 guide; integral-LS makes the exact ratio
%        non-critical, but load gets a touch more weight for R_s.
%     4. Every motor is GUARANTEED >= 1 speed_ramp window (the window that
%        carries the L_d-identifying information), by locking 1 speed_ramp per
%        motor; the remaining 4 windows are filled from the quota pool.
%     5. New field motor_id (int32, 1..n_motor).
%
%   The fault eps = [eps_R, eps_psi] is drawn INDEPENDENTLY per window (the 5
%   windows of one motor share params but may have different faults). X_ref is
%   always healthy (eps = [0 0]); X_diag uses the drawn eps. Both use the SAME
%   drive functions, different measurement-noise seeds -- identical to v1.
%
%   Returns a struct (main_v2 verifies then saves it). Reuses the unchanged
%   simulate_window.m; only the disturbance switch gains the two ramp cases.
%
%   RNG: every stochastic element is driven by its own RandStream seeded from
%   base_seed with non-overlapping offset blocks, so the whole split is
%   bit-reproducible.

    C        = constants();
    MN       = C.MOTOR_NOMINAL;
    T_WINDOW = C.T_WINDOW;
    n_total  = n_motor * 5;

    % --- disturbance assignment (exact quota + 1 locked speed_ramp / motor) ---
    dtypes = assign_disturbances(n_motor, base_seed);   % cell(n_total,1)

    % --- preallocate ---
    X_ref  = zeros(n_total, T_WINDOW, 5, 'single');
    X_diag = zeros(n_total, T_WINDOW, 5, 'single');
    y      = zeros(n_total, 2, 'single');
    motor_params = repmat(struct('R_s', 0, 'L_d', 0, 'L_q', 0, 'psi_f', 0), ...
                          n_total, 1);
    disturbance_type = cell(n_total, 1);
    motor_id = zeros(n_total, 1, 'int32');

    fprintf('Generating %s (%d motors x 5 = %d windows, +/-%d%% perturbation)...\n', ...
            split_name, n_motor, n_total, round(param_perturbation*100));

    s = 0;   % global window index (1..n_total)
    for m = 1:n_motor
        % --- motor params: drawn once, shared across this motor's 5 windows ---
        rs = RandStream('mt19937ar', 'Seed', base_seed + m);
        motor.R_s   = MN.R_s   * (1 + (-param_perturbation + 2*param_perturbation*rand(rs)));
        motor.L_d   = MN.L_d   * (1 + (-param_perturbation + 2*param_perturbation*rand(rs)));
        motor.L_q   = MN.L_q   * (1 + (-param_perturbation + 2*param_perturbation*rand(rs)));
        motor.psi_f = MN.psi_f * (1 + (-param_perturbation + 2*param_perturbation*rand(rs)));

        for w = 1:5
            s = s + 1;
            dname = dtypes{s};

            % --- fault: per-window, independent (20% heavy, else light;
            %     10%/10% chance of single fault) ---
            rf = RandStream('mt19937ar', 'Seed', base_seed + 2000000 + s);
            if rand(rf) < 0.2
                eps_R   = 0.5 + 0.5 * rand(rf);
                eps_psi = 0.5 + 0.5 * rand(rf);
            else
                eps_R   = 0.5 * rand(rf);
                eps_psi = 0.5 * rand(rf);
            end
            if rand(rf) < 0.1, eps_R   = 0; end
            if rand(rf) < 0.1, eps_psi = 0; end

            % --- working-condition drive functions ---
            rc = RandStream('mt19937ar', 'Seed', base_seed + 1000000 + s);
            switch dname
                case 'speed_step',   [u_d_f, u_q_f, w_f] = make_speed_step(rc);
                case 'speed_ramp',   [u_d_f, u_q_f, w_f] = make_speed_ramp(rc);
                case 'load_step',    [u_d_f, u_q_f, w_f] = make_load_step(rc);
                case 'load_ramp',    [u_d_f, u_q_f, w_f] = make_load_ramp(rc);
                case 'voltage_step', [u_d_f, u_q_f, w_f] = make_voltage_step(rc);
                otherwise, error('unknown disturbance type: %s', dname);
            end

            % --- simulate X_ref (healthy) and X_diag (faulted), same drives ---
            rn_ref  = RandStream('mt19937ar', 'Seed', base_seed + 3000000 + s);
            rn_diag = RandStream('mt19937ar', 'Seed', base_seed + 4000000 + s);
            X_ref_i  = simulate_window(motor, [0, 0],            u_d_f, u_q_f, w_f, rn_ref);
            X_diag_i = simulate_window(motor, [eps_R, eps_psi],  u_d_f, u_q_f, w_f, rn_diag);

            % --- normalise to per-unit and store ---
            X_ref(s, :, :)  = reshape(normalize_to_pu(X_ref_i,  C), 1, T_WINDOW, 5);
            X_diag(s, :, :) = reshape(normalize_to_pu(X_diag_i, C), 1, T_WINDOW, 5);
            y(s, :)             = [eps_R, eps_psi];
            motor_params(s)     = motor;
            disturbance_type{s} = dname;
            motor_id(s)         = int32(m);
        end

        if mod(m, 100) == 0
            fprintf('  %d/%d motors done\n', m, n_motor);
        end
    end

    data = struct( ...
        'X_ref',            X_ref, ...
        'X_diag',           X_diag, ...
        'y',                y, ...
        'motor_params',     motor_params, ...
        'disturbance_type', {disturbance_type}, ...
        'motor_id',         motor_id);
end


% ========================================================================
function dtypes = assign_disturbances(n_motor, base_seed)
%ASSIGN_DISTURBANCES  Exact split-level quota with 1 locked speed_ramp/motor.
%
%   speed_ramp is supplied entirely by the per-motor lock (exactly n_motor =
%   20% of n_total). The other four conditions fill the remaining 4*n_motor
%   slots with exact counts, so the global proportions land precisely on
%   30/20/20/10/20 with zero sampling noise -- and every motor is guaranteed
%   one speed_ramp.

    n_total = n_motor * 5;
    rq = RandStream('mt19937ar', 'Seed', base_seed + 9000000);

    other_names = {'speed_step', 'load_step', 'load_ramp', 'voltage_step'};
    other_frac  = [0.25, 0.20, 0.15, 0.20];      % of n_total (sum = 0.80);
                                                 % speed_ramp = 20% via the lock

    counts = round(other_frac * n_total);
    % largest-remainder fix so sum(counts) == 4*n_motor exactly
    target = 4 * n_motor;
    [~, order] = sort(other_frac, 'descend');
    idx = 1;
    while sum(counts) ~= target
        j = order(mod(idx-1, numel(order)) + 1);
        counts(j) = counts(j) + sign(target - sum(counts));
        idx = idx + 1;
    end

    % build the pool of the four non-locked conditions, then shuffle
    pool = cell(target, 1);
    pos = 0;
    for k = 1:numel(other_names)
        for r = 1:counts(k)
            pos = pos + 1;
            pool{pos} = other_names{k};
        end
    end
    pool = pool(randperm(rq, target));

    % deal: each motor gets 1 speed_ramp in a random slot + 4 from the pool
    dtypes = cell(n_total, 1);
    pp = 0;
    for m = 1:n_motor
        slot0    = (m - 1) * 5;
        lockslot = randi(rq, 5);          % which of the 5 windows is speed_ramp
        for j = 1:5
            if j == lockslot
                dtypes{slot0 + j} = 'speed_ramp';
            else
                pp = pp + 1;
                dtypes{slot0 + j} = pool{pp};
            end
        end
    end
end


% ========================================================================
function X_pu = normalize_to_pu(X_phys, C)
%NORMALIZE_TO_PU  Channel order: [u_d, u_q, i_d, i_q, omega_e] (same as v1).
    X_pu = X_phys;
    X_pu(:, 1) = X_phys(:, 1) / C.U_base;
    X_pu(:, 2) = X_phys(:, 2) / C.U_base;
    X_pu(:, 3) = X_phys(:, 3) / C.I_base;
    X_pu(:, 4) = X_phys(:, 4) / C.I_base;
    X_pu(:, 5) = X_phys(:, 5) / C.omega_base;
end
