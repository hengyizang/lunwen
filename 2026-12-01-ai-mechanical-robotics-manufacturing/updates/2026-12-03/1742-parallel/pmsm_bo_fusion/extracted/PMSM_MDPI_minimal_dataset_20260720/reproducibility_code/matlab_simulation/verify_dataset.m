function verify_dataset(filename)
%VERIFY_DATASET  Mandatory sanity checks (MATLAB_AI_INSTRUCTIONS.md s6).
%   Runs 5 checks; the physics-residual check (4/5) is the most important -- it
%   is what exposes a simulation bug. Any assertion failure stops generation.
    C        = constants();
    U_base   = C.U_base;
    I_base   = C.I_base;
    omega_base = C.omega_base;
    DT       = C.DT;
    PASS     = char(9989);   % built at runtime so this source stays ASCII

    fprintf('=== Verifying %s ===\n', filename);
    data = load(filename);

    % Check 1: shapes
    n = size(data.X_ref, 1);
    assert(isequal(size(data.X_ref),  [n, 300, 5]), 'X_ref shape mismatch');
    assert(isequal(size(data.X_diag), [n, 300, 5]), 'X_diag shape mismatch');
    assert(isequal(size(data.y),      [n, 2]),      'y shape mismatch');
    fprintf('  [1/5] Shape check: OK (n=%d)\n', n);

    % Check 2: value ranges
    assert(all(abs(data.X_ref(:))  < 5), 'X_ref values out of range');
    assert(all(abs(data.X_diag(:)) < 5), 'X_diag values out of range');
    assert(all(data.y(:) >= 0 & data.y(:) <= 1), 'y not in [0,1]');
    fprintf('  [2/5] Value range check: OK\n');

    % Check 3: fault distribution (~20% heavy)
    heavy_ratio = mean(data.y(:, 1) > 0.5);
    assert(abs(heavy_ratio - 0.2) < 0.07, ...
           sprintf('Heavy fault ratio = %.2f, expected ~0.2', heavy_ratio));
    fprintf('  [3/5] Fault distribution: OK (heavy ratio = %.2f)\n', heavy_ratio);

    % Check 4: physics residual on X_ref (CRITICAL).
    % Expected magnitude is set by the measurement noise propagated through the
    % central-difference di/dt: ~ sigma_meas * sqrt(2)/DT * L_d ~ 2.1 V.
    fprintf('  [4/5] Physics residual check on 5 random samples:\n');
    for k = 1:5
        idx    = randi(n);
        sample = squeeze(data.X_ref(idx, :, :));
        motor  = data.motor_params(idx);

        % De-normalise to physical units.
        u_d     = double(sample(:, 1)) * U_base;
        u_q     = double(sample(:, 2)) * U_base;
        i_d     = double(sample(:, 3)) * I_base;
        i_q     = double(sample(:, 4)) * I_base;
        omega_e = double(sample(:, 5)) * omega_base;

        % Central-difference di/dt.
        di_d_dt = (i_d(3:end) - i_d(1:end-2)) / (2 * DT);
        di_q_dt = (i_q(3:end) - i_q(1:end-2)) / (2 * DT);

        % d-q residuals (X_ref is healthy, eps = 0).
        r_d = u_d(2:end-1) - motor.R_s * i_d(2:end-1) - motor.L_d * di_d_dt ...
              + omega_e(2:end-1) .* motor.L_q .* i_q(2:end-1);
        r_q = u_q(2:end-1) - motor.R_s * i_q(2:end-1) - motor.L_q * di_q_dt ...
              - omega_e(2:end-1) .* motor.L_d .* i_d(2:end-1) ...
              - omega_e(2:end-1) * motor.psi_f;

        max_r_d  = max(abs(r_d));
        max_r_q  = max(abs(r_q));
        mean_r_d = mean(abs(r_d));
        mean_r_q = mean(abs(r_q));

        fprintf('    Sample %d: max|r_d|=%.4f, max|r_q|=%.4f, mean|r_d|=%.4f, mean|r_q|=%.4f\n', ...
                idx, max_r_d, max_r_q, mean_r_d, mean_r_q);

        assert(mean_r_d < 5, sprintf('r_d residual too large (%.4f), simulation bug', mean_r_d));
        assert(mean_r_q < 5, sprintf('r_q residual too large (%.4f), simulation bug', mean_r_q));
    end
    fprintf('     Physics residual check: OK\n');

    % Check 5: disturbance distribution
    counts = zeros(3, 1);
    for i = 1:n
        switch data.disturbance_type{i}
            case 'speed_step',   counts(1) = counts(1) + 1;
            case 'load_step',    counts(2) = counts(2) + 1;
            case 'voltage_step', counts(3) = counts(3) + 1;
        end
    end
    fprintf('  [5/5] Disturbance distribution: speed=%d, load=%d, voltage=%d\n', ...
            counts(1), counts(2), counts(3));
    assert(all(counts > 0.25*n), 'Disturbance distribution unbalanced');

    fprintf('\n%s %s passed all checks\n\n', PASS, filename);
end
