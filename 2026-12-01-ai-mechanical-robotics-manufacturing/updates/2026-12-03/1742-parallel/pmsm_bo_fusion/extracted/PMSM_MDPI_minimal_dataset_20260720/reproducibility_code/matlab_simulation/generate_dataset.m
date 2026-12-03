function generate_dataset(split_name, n_samples, param_perturbation, output_file)
%GENERATE_DATASET  Generate one split of (X_ref, X_diag, y, motor_params, type).
%
%   For every sample i:
%     - one motor is drawn (params within +/- param_perturbation),
%     - one fault (eps_R, eps_psi) is drawn (80% light, 20% heavy),
%     - one working condition is drawn,
%     - X_ref  is simulated with the SAME motor + SAME condition, fault = [0 0],
%     - X_diag is simulated with the SAME motor + SAME condition, fault = eps,
%       using a DIFFERENT noise seed than X_ref.
%
%   Output saved with -v7.3.
    C             = constants();
    MOTOR_NOMINAL = C.MOTOR_NOMINAL;
    T_WINDOW      = C.T_WINDOW;
    base_seed     = C.seed_map.(split_name);   % per-split master seed

    % Preallocate.
    X_ref  = zeros(n_samples, T_WINDOW, 5, 'single');
    X_diag = zeros(n_samples, T_WINDOW, 5, 'single');
    y      = zeros(n_samples, 2, 'single');
    motor_params = repmat(struct('R_s', 0, 'L_d', 0, 'L_q', 0, 'psi_f', 0), ...
                          n_samples, 1);   % (N x 1) struct array
    disturbance_type = cell(n_samples, 1);

    disturbance_names = {'speed_step', 'load_step', 'voltage_step'};

    fprintf('Generating %s (%d samples, +/-%d%% perturbation)...\n', ...
            split_name, n_samples, round(param_perturbation*100));

    for i = 1:n_samples
        % Per-sample stream: drives motor params, fault, condition choice and
        % the working-condition randomness (reproducible).
        rng_sample = RandStream('mt19937ar', 'Seed', base_seed + i);

        % Step 1: sample this motor's parameters (each one independently).
        motor.R_s   = MOTOR_NOMINAL.R_s   * (1 + (-param_perturbation + 2*param_perturbation*rand(rng_sample)));
        motor.L_d   = MOTOR_NOMINAL.L_d   * (1 + (-param_perturbation + 2*param_perturbation*rand(rng_sample)));
        motor.L_q   = MOTOR_NOMINAL.L_q   * (1 + (-param_perturbation + 2*param_perturbation*rand(rng_sample)));
        motor.psi_f = MOTOR_NOMINAL.psi_f * (1 + (-param_perturbation + 2*param_perturbation*rand(rng_sample)));

        % Step 2: sample the fault (80% light-medium, 20% heavy), R/psi independent.
        if rand(rng_sample) < 0.8
            eps_R   = 0.5 * rand(rng_sample);
            eps_psi = 0.5 * rand(rng_sample);
        else
            eps_R   = 0.5 + 0.5 * rand(rng_sample);
            eps_psi = 0.5 + 0.5 * rand(rng_sample);
        end

        % Step 3: choose the working-condition type.
        dist_idx  = randi(rng_sample, 3);
        dist_name = disturbance_names{dist_idx};

        % Step 4: build the working-condition drive functions.
        switch dist_name
            case 'speed_step',   [u_d_f, u_q_f, w_f] = make_speed_step(rng_sample);
            case 'load_step',    [u_d_f, u_q_f, w_f] = make_load_step(rng_sample);
            case 'voltage_step', [u_d_f, u_q_f, w_f] = make_voltage_step(rng_sample);
        end

        % Step 5: simulate X_ref (healthy, eps = 0), own noise seed.
        rng_noise_ref = RandStream('mt19937ar', 'Seed', base_seed + i*2);
        X_ref_i = simulate_window(motor, [0, 0], u_d_f, u_q_f, w_f, rng_noise_ref);

        % Step 6: simulate X_diag (faulted), SAME condition, different noise seed.
        rng_noise_diag = RandStream('mt19937ar', 'Seed', base_seed + i*2 + 1);
        X_diag_i = simulate_window(motor, [eps_R, eps_psi], u_d_f, u_q_f, w_f, rng_noise_diag);

        % Step 7: normalise to per-unit.
        X_ref_i_pu  = normalize_to_pu(X_ref_i, C);
        X_diag_i_pu = normalize_to_pu(X_diag_i, C);

        % Step 8: store (reshape so the leading sample dim is explicit).
        X_ref(i, :, :)  = reshape(X_ref_i_pu,  1, T_WINDOW, 5);
        X_diag(i, :, :) = reshape(X_diag_i_pu, 1, T_WINDOW, 5);
        y(i, :) = [eps_R, eps_psi];
        motor_params(i) = motor;
        disturbance_type{i} = dist_name;

        if mod(i, 100) == 0
            fprintf('  %d/%d done\n', i, n_samples);
        end
    end

    save(output_file, 'X_ref', 'X_diag', 'y', 'motor_params', ...
         'disturbance_type', '-v7.3');
    fprintf('Saved to %s\n', output_file);
end

function X_pu = normalize_to_pu(X_phys, C)
%NORMALIZE_TO_PU  Channel order: [u_d, u_q, i_d, i_q, omega_e].
    X_pu = X_phys;
    X_pu(:, 1) = X_phys(:, 1) / C.U_base;
    X_pu(:, 2) = X_phys(:, 2) / C.U_base;
    X_pu(:, 3) = X_phys(:, 3) / C.I_base;
    X_pu(:, 4) = X_phys(:, 4) / C.I_base;
    X_pu(:, 5) = X_phys(:, 5) / C.omega_base;
end
