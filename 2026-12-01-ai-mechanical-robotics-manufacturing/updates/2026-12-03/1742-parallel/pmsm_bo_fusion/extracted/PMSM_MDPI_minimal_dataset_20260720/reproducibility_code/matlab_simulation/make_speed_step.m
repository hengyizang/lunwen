function [u_d_func, u_q_func, omega_e_func] = make_speed_step(rng_handle)
%MAKE_SPEED_STEP  Working condition 1: omega_e steps low<->high, u_d/u_q held.
    C = constants();
    p             = C.MOTOR_NOMINAL.p;
    DT            = C.DT;
    T_STEADY_PRE  = C.T_STEADY_PRE;
    T_DISTURBANCE = C.T_DISTURBANCE;

    omega_low  = 800  * p * 2*pi/60;   % ~= 335 rad/s
    omega_high = 1200 * p * 2*pi/60;   % ~= 502 rad/s

    % random direction
    if rand(rng_handle) < 0.5
        omega_a = omega_low;  omega_b = omega_high;
    else
        omega_a = omega_high; omega_b = omega_low;
    end

    t_dist_start = T_STEADY_PRE * DT;
    t_dist_end   = (T_STEADY_PRE + T_DISTURBANCE) * DT;
    t_trans_end  = t_dist_start + 0.3 * (t_dist_end - t_dist_start);

    u_d_const = 5.0  + (-1 + 2*rand(rng_handle));
    u_q_const = 20.0 + (-2 + 4*rand(rng_handle));

    j_d = make_jitter_state(rng_handle);
    j_q = make_jitter_state(rng_handle);

    u_d_func     = @(t) add_voltage_jitter(u_d_const, t, j_d);
    u_q_func     = @(t) add_voltage_jitter(u_q_const, t, j_q);
    omega_e_func = @(t) smooth_step(t, t_dist_start, t_trans_end, omega_a, omega_b);
end
