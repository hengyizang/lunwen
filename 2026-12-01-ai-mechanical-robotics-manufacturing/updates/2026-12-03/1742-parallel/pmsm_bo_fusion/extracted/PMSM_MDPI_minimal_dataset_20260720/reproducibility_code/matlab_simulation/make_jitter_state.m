function js = make_jitter_state(rng_handle)
%MAKE_JITTER_STATE  Per-sample random amplitudes/phases for add_voltage_jitter.
%   rng_handle is a RandStream so each sample is independent and reproducible.
    js.a1 = 0.3 + 0.3*rand(rng_handle);
    js.a2 = 0.2 + 0.2*rand(rng_handle);
    js.a3 = 0.1 + 0.2*rand(rng_handle);
    js.p1 = 2*pi*rand(rng_handle);
    js.p2 = 2*pi*rand(rng_handle);
    js.p3 = 2*pi*rand(rng_handle);
end
