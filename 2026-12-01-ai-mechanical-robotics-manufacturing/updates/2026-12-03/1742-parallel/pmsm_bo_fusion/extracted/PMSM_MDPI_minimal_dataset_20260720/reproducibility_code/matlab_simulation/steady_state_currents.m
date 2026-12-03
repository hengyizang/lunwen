function [i_d_0, i_q_0] = steady_state_currents(motor, u_d_t0, u_q_t0, omega_e_t0)
%STEADY_STATE_CURRENTS  Analytic steady-state (i_d, i_q) at t = 0.
%   Sets di_d/dt = di_q/dt = 0 and solves the resulting 2x2 linear system so the
%   window starts in steady state. Required -- never initialise with zeros, or
%   the first ~50 steps drown the disturbance in the initial transient.
    A = [motor.R_s,                -omega_e_t0 * motor.L_q;
         omega_e_t0 * motor.L_d,    motor.R_s];
    b = [u_d_t0;
         u_q_t0 - omega_e_t0 * motor.psi_f];
    sol = A \ b;
    i_d_0 = sol(1);
    i_q_0 = sol(2);
end
