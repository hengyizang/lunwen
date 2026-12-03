function X = simulate_window_full(motor, fault, u_d_func, u_q_func, omega_e_func, rng_noise, opts)
%SIMULATE_WINDOW_FULL  Like simulate_window, but adds STRUCTURAL non-ideal
%   factors that change the d-q ODE itself (cannot be done as post-processing):
%       opts.sat_kd, opts.sat_kq   magnetic saturation  L(i)=L0/(1+k*(i/Ib)^2)   (0 = off)
%       opts.L_dq                  cross-coupling inductance [H]                  (0 = off)
%       opts.R_c                   iron-loss parallel resistance [Ohm]            (0/Inf = off)
%
%   With all three off (0,0,0,Inf) this reduces EXACTLY to simulate_window.
%   Returns X = [u_d, u_q, i_d, i_q, omega_e] (T x 5) in physical units.
%   The terminal current (active + core) is what is reported as i_d,i_q.
%
%   Implementation notes:
%   - Saturation: L_d,L_q are evaluated at the instantaneous active current
%     inside the ODE rhs (state-dependent inductance).
%   - Cross-coupling makes the system implicit in (di_d/dt, di_q/dt):
%        [L_d  L_dq; L_dq  L_q] * d/dt[i_d;i_q] = rhs
%     solved by inverting the 2x2 inductance matrix each step.
%   - Iron loss: a parallel R_c carries i_core = u/ R_c (in each axis, the
%     resistive core branch); the inductive (active) current is the state, and
%     the measured terminal current = active + core. R_c large => negligible.

    C        = constants();
    DT       = C.DT;
    T_WINDOW = C.T_WINDOW;
    I_base   = C.I_base;

    if nargin < 7 || isempty(opts), opts = struct(); end
    if ~isfield(opts,'sat_kd'), opts.sat_kd = 0; end
    if ~isfield(opts,'sat_kq'), opts.sat_kq = 0; end
    if ~isfield(opts,'L_dq'),   opts.L_dq   = 0; end
    if ~isfield(opts,'R_c'),    opts.R_c    = Inf; end

    % Inject fault: R_s grows, psi_f shrinks; L_d/L_q unaffected (same as base).
    mu       = motor;
    mu.R_s   = motor.R_s   * (1 + fault(1));
    mu.psi_f = motor.psi_f * (1 - fault(2));

    Ld0 = mu.L_d; Lq0 = mu.L_q; Rs = mu.R_s; psi = mu.psi_f;
    kd = opts.sat_kd; kq = opts.sat_kq; Ldq = opts.L_dq; Rc = opts.R_c;
    Ib2 = I_base^2;

    % Saturated inductance with a physical floor: real cores retain a residual
    % inductance (deep saturation does not drive L to zero). Floor at 25% of L0
    % keeps the inductance matrix non-singular under extreme OOD currents.
    Ldf = @(id) max(Ld0 ./ (1 + kd .* (id.^2)/Ib2), 0.25*Ld0);
    Lqf = @(iq) max(Lq0 ./ (1 + kq .* (iq.^2)/Ib2), 0.25*Lq0);

    % Steady-state IC from the BASE (unsaturated, no-coupling) model is a fine
    % starting point; the integrator settles the rest.
    [i_d_0, i_q_0] = steady_state_currents(mu, u_d_func(0), u_q_func(0), omega_e_func(0));

    t_eval  = (0 : DT : (T_WINDOW-1)*DT);
    options = odeset('RelTol', 1e-6, 'AbsTol', 1e-8);

    function dy = rhs(t, y)
        id = y(1); iq = y(2);
        ud = u_d_func(t); uq = u_q_func(t); we = omega_e_func(t);
        % iron-loss core branch draws i_core = u/Rc; active (inductive) current
        % is the integrated state; subtract core current's effect on the
        % resistive drop is via terminal. Standard parallel-Rc d-q: the EMF node
        % voltage drives both branches; we model core loss as an extra current
        % that does NOT flow through L, so the L-branch sees (i_active)=state.
        Ld = Ldf(id); Lq = Lqf(iq);
        % voltage equations on the inductive branch (active current = state):
        rd = ud - Rs*id + we*Lq*iq;
        rq = uq - Rs*iq - we*Ld*id - we*psi;
        % inductance matrix (cross-coupling couples the derivatives)
        M = [Ld, Ldq; Ldq, Lq];
        dyv = M \ [rd; rq];
        dy = [dyv(1); dyv(2)];
    end

    [t_out, y_out] = ode45(@rhs, t_eval, [i_d_0; i_q_0], options);

    i_d_active = y_out(:,1);
    i_q_active = y_out(:,2);

    u_d     = arrayfun(u_d_func, t_out);
    u_q     = arrayfun(u_q_func, t_out);
    omega_e = arrayfun(omega_e_func, t_out);

    % iron loss: terminal current = active + core; core = u / R_c (resistive)
    if isfinite(Rc) && Rc > 0
        i_d = i_d_active + u_d / Rc;
        i_q = i_q_active + u_q / Rc;
    else
        i_d = i_d_active; i_q = i_q_active;
    end

    % current measurement noise (same as base, added AFTER integration)
    sigma_phys = C.NOISE.current_meas_noise * I_base;
    i_d = i_d + sigma_phys * randn(rng_noise, size(i_d));
    i_q = i_q + sigma_phys * randn(rng_noise, size(i_q));

    X = [u_d, u_q, i_d, i_q, omega_e];
end
