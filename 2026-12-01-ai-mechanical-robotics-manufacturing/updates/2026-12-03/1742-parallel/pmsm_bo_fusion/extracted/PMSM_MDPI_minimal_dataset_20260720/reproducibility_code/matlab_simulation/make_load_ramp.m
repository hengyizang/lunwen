function [u_d_func, u_q_func, omega_e_func] = make_load_ramp(rng_handle)
%MAKE_LOAD_RAMP  v2 working condition: u_q LINEAR ramp across the whole window,
%   omega_e held constant. Open-loop voltage surrogate for a load change -- the
%   ramped q-axis voltage modulates the torque-producing current i_q, which is
%   functionally equivalent to a load-torque variation under steady state while
%   keeping the open-loop voltage-excitation paradigm (no torque/PI model).
%
%   Mirrors make_load_step: same omega_e operating point, same u_d sampling,
%   same +/-(7-9) V magnitude on u_q, same voltage jitter. The only change is
%   smooth_step  ->  linear ramp spanning the entire 300-step window.

    C        = constants();
    p        = C.MOTOR_NOMINAL.p;
    DT       = C.DT;
    T_WINDOW = C.T_WINDOW;

    % omega_e held constant (same operating point as make_load_step)
    omega_const = 0.5*(800 + 1200) * p * 2*pi/60 ...
                  + (-10 + 20*rand(rng_handle));

    % u_q linear ramp: start 15+/-2 V, change +/-(7-9) V (matches load_step)
    u_q_start = 15.0 + (-2 + 4*rand(rng_handle));
    direction = sign(rand(rng_handle) - 0.5);            % +/-1
    u_q_delta = direction * (8.0 + (-1 + 2*rand(rng_handle)));  % magnitude 7-9 V
    u_q_end   = u_q_start + u_q_delta;

    % constant u_d (same sampling as make_load_step)
    u_d_const = -2 + 4*rand(rng_handle);

    % Whole-window linear ramp; reaches u_q_end exactly at the last sample.
    t_total = (T_WINDOW - 1) * DT;

    j_d = make_jitter_state(rng_handle);
    j_q = make_jitter_state(rng_handle);

    u_d_func     = @(t) add_voltage_jitter(u_d_const, t, j_d);
    u_q_func     = @(t) add_voltage_jitter( ...
        u_q_start + (u_q_end - u_q_start) * (t / t_total), t, j_q);
    omega_e_func = @(t) omega_const;
end
