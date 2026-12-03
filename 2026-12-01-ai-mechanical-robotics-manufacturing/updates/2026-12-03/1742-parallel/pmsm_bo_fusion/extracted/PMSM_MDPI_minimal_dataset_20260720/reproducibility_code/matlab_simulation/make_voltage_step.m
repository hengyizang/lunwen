function [u_d_func, u_q_func, omega_e_func] = make_voltage_step(rng_handle)
%MAKE_VOLTAGE_STEP  Working condition 3: omega_e held, a random u_d OR u_q step.
    C = constants();
    p             = C.MOTOR_NOMINAL.p;
    DT            = C.DT;
    T_STEADY_PRE  = C.T_STEADY_PRE;
    T_DISTURBANCE = C.T_DISTURBANCE;

    omega_const = 0.5*(800 + 1200) * p * 2*pi/60 ...
                  + (-10 + 20*rand(rng_handle));

    mag       = 5.0;
    direction = sign(rand(rng_handle) - 0.5);
    step_size = direction * (mag + (-1 + 2*rand(rng_handle)));

    t_dist_start = T_STEADY_PRE * DT;
    t_dist_end   = (T_STEADY_PRE + T_DISTURBANCE) * DT;
    t_trans_end  = t_dist_start + 0.3 * (t_dist_end - t_dist_start);

    if rand(rng_handle) < 0.5
        % u_d step
        u_d_pre   = 2.0 + (-1 + 2*rand(rng_handle));
        u_d_post  = u_d_pre + step_size;
        u_q_const = 18.0 + (-2 + 4*rand(rng_handle));
        j_d = make_jitter_state(rng_handle);
        j_q = make_jitter_state(rng_handle);
        u_d_func = @(t) add_voltage_jitter( ...
            smooth_step(t, t_dist_start, t_trans_end, u_d_pre, u_d_post), t, j_d);
        u_q_func = @(t) add_voltage_jitter(u_q_const, t, j_q);
    else
        % u_q step
        u_d_const = -2 + 4*rand(rng_handle);
        u_q_pre   = 18.0 + (-2 + 4*rand(rng_handle));
        u_q_post  = u_q_pre + step_size;
        j_d = make_jitter_state(rng_handle);
        j_q = make_jitter_state(rng_handle);
        u_d_func = @(t) add_voltage_jitter(u_d_const, t, j_d);
        u_q_func = @(t) add_voltage_jitter( ...
            smooth_step(t, t_dist_start, t_trans_end, u_q_pre, u_q_post), t, j_q);
    end
    omega_e_func = @(t) omega_const;
end
