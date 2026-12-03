function val = add_voltage_jitter(base_val, t, jitter_state)
%ADD_VOLTAGE_JITTER  Low-frequency 3-sine voltage reference jitter.
%   sigma = 0.5 V and freq = 200 Hz are HARD-CODED hard constraints. The jitter
%   keeps the steady segment non-constant so an attention model cannot degrade
%   to a pure position bias.
    sigma = 0.5;    % [V] hard-coded
    freq  = 200;    % [Hz] hard-coded

    jitter = jitter_state.a1 * sin(2*pi*freq*t       + jitter_state.p1) ...
           + jitter_state.a2 * sin(2*pi*freq*1.7*t   + jitter_state.p2) ...
           + jitter_state.a3 * sin(2*pi*freq*2.3*t   + jitter_state.p3);

    val = base_val + sigma * jitter;
end
