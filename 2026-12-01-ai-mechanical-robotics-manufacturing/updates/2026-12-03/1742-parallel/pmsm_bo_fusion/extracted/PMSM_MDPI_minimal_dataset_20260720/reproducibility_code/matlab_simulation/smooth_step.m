function val = smooth_step(t, t0, t1, val0, val1)
%SMOOTH_STEP  C2-continuous 5th-order smooth transition (6s^5 - 15s^4 + 10s^3).
%   Used for every step in u_d / u_q / omega_e so ode45 does not blow up its
%   step size near a discontinuity. Do NOT replace with a hard (C0) step.
    if t < t0
        val = val0;
    elseif t > t1
        val = val1;
    else
        s = (t - t0) / (t1 - t0);
        smooth = 6*s^5 - 15*s^4 + 10*s^3;
        val = val0 + (val1 - val0) * smooth;
    end
end
