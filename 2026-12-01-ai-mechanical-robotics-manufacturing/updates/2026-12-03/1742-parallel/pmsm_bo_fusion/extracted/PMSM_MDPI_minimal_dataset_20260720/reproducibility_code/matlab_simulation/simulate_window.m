function X = simulate_window(motor, fault, u_d_func, u_q_func, omega_e_func, rng_noise)
%SIMULATE_WINDOW  Simulate one T=300 d-q current window in PHYSICAL units.
%
%   motor        : struct with R_s, L_d, L_q, psi_f (this motor's params)
%   fault        : [eps_R, eps_psi]   (use [0 0] for the healthy X_ref window)
%   u_d/u_q/w_e  : function handles of t (same handles for X_ref and X_diag)
%   rng_noise    : RandStream for the current measurement noise
%
%   Returns X = [u_d, u_q, i_d, i_q, omega_e] (T x 5) in physical units.
    C        = constants();
    DT       = C.DT;
    T_WINDOW = C.T_WINDOW;
    I_base   = C.I_base;

    % Inject fault: R_s grows, psi_f shrinks; L_d/L_q unaffected.
    motor_used       = motor;
    motor_used.R_s   = motor.R_s   * (1 + fault(1));
    motor_used.psi_f = motor.psi_f * (1 - fault(2));

    % Steady-state analytic initial condition (NOT zeros).
    [i_d_0, i_q_0] = steady_state_currents(motor_used, ...
        u_d_func(0), u_q_func(0), omega_e_func(0));

    % ode45 with rtol=1e-6, atol=1e-8 (no Forward Euler / fixed-step RK4).
    t_eval  = (0 : DT : (T_WINDOW-1)*DT);
    options = odeset('RelTol', 1e-6, 'AbsTol', 1e-8);

    dydt = @(t, y) [
        (u_d_func(t) - motor_used.R_s * y(1) + omega_e_func(t) * motor_used.L_q * y(2)) / motor_used.L_d;
        (u_q_func(t) - motor_used.R_s * y(2) - omega_e_func(t) * motor_used.L_d * y(1) - omega_e_func(t) * motor_used.psi_f) / motor_used.L_q;
    ];

    [t_out, y_out] = ode45(dydt, t_eval, [i_d_0; i_q_0], options);

    i_d = y_out(:, 1);
    i_q = y_out(:, 2);

    % Drive signals sampled at the output times.
    u_d     = arrayfun(u_d_func, t_out);
    u_q     = arrayfun(u_q_func, t_out);
    omega_e = arrayfun(omega_e_func, t_out);

    % Current measurement noise -- added AFTER integration, never inside the ODE.
    sigma_phys = C.NOISE.current_meas_noise * I_base;
    i_d = i_d + sigma_phys * randn(rng_noise, size(i_d));
    i_q = i_q + sigma_phys * randn(rng_noise, size(i_q));

    % Stack to [T, 5] in physical units.
    X = [u_d, u_q, i_d, i_q, omega_e];
end
