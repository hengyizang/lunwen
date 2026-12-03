function [u_d_func, u_q_func, omega_e_func] = make_speed_ramp(rng_handle)
%MAKE_SPEED_RAMP  v2 working condition: omega_e LINEAR ramp across the whole
%   window, u_d/u_q held constant. Mirrors the make_speed_step interface
%   (returns 3 function handles of t) so it plugs straight into the existing
%   simulate_window pipeline.
%
%   Difference vs make_speed_step:
%     - omega_e is a *linear* ramp over the entire 300-step window (NOT a
%       smooth_step). This continuously sweeps the operating point so that
%       omega_e*i_d and omega_e become linearly independent within a single
%       window, which is what lets L_d be separated from psi_f.
%     - u_d / u_q are constant working points, copied verbatim from
%       make_speed_step, and carry the SAME 200 Hz voltage jitter as every
%       other condition (so ramp windows are not distributionally distinct).

    C        = constants();
    p        = C.MOTOR_NOMINAL.p;
    DT       = C.DT;
    T_WINDOW = C.T_WINDOW;

    rpm2rad = 2*pi/60 * p;   % mechanical RPM -> electrical rad/s (p pole pairs)

    % --- omega ramp endpoints (mechanical RPM) ---
    %   start : 1000-2000 RPM   end : 800-2200 RPM   with |delta| >= 200 RPM
    omega_start_rpm = 1000 + 1000 * rand(rng_handle);
    omega_end_rpm   = 800  + 1400 * rand(rng_handle);
    while abs(omega_end_rpm - omega_start_rpm) < 200
        omega_end_rpm = 800 + 1400 * rand(rng_handle);
    end
    omega_start = omega_start_rpm * rpm2rad;
    omega_end   = omega_end_rpm   * rpm2rad;

    % Whole-window linear ramp. simulate_window evaluates t in [0, (T-1)*DT],
    % so t_total = (T-1)*DT makes omega reach omega_end exactly at the last
    % sample and never extrapolates past it.
    t_total = (T_WINDOW - 1) * DT;
    omega_e_func = @(t) omega_start + (omega_end - omega_start) * (t / t_total);

    % Constant u_d/u_q working point (identical sampling to make_speed_step),
    % wrapped in the standard voltage jitter.
    u_d_const = 5.0  + (-1 + 2*rand(rng_handle));
    u_q_const = 20.0 + (-2 + 4*rand(rng_handle));

    j_d = make_jitter_state(rng_handle);
    j_q = make_jitter_state(rng_handle);

    u_d_func = @(t) add_voltage_jitter(u_d_const, t, j_d);
    u_q_func = @(t) add_voltage_jitter(u_q_const, t, j_q);
end
