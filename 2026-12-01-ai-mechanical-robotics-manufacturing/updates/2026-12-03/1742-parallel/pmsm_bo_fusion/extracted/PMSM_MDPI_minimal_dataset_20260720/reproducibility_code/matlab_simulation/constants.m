function C = constants()
%CONSTANTS  Hard-constraint constants for the PMSM fault-diagnosis dataset.
%
%   C = constants() returns a struct holding EVERY numeric constant defined in
%   MATLAB_AI_INSTRUCTIONS.md s1. These are HARD CONSTRAINTS copied verbatim --
%   do not "optimize" or change any value.
%
%   Why a function and not a bare script: MATLAB functions do not inherit a
%   script workspace, so every helper (make_speed_step, simulate_window, ...)
%   pulls its constants by calling `C = constants();`. No numeric value differs
%   from the spec; only the access mechanism changes.

    % --- s1.1 Nominal motor parameters (do not modify) ---
    C.MOTOR_NOMINAL.R_s   = 1.0;     % [Ohm]
    C.MOTOR_NOMINAL.L_d   = 5e-3;    % [H]
    C.MOTOR_NOMINAL.L_q   = 5e-3;    % [H]  (L_d == L_q for SPMSM)
    C.MOTOR_NOMINAL.psi_f = 0.1;     % [Wb]
    C.MOTOR_NOMINAL.p     = 4;       % pole pairs
    C.MOTOR_NOMINAL.J     = 1e-3;    % [kg*m^2]

    % --- Time constants (do not modify) ---
    C.SAMPLING_RATE = 10000;                  % [Hz]
    C.DT            = 1.0 / C.SAMPLING_RATE;   % [s] = 0.1 ms
    C.T_WINDOW      = 300;                     % window length [steps]
    C.T_STEADY_PRE  = 100;                     % initial steady segment
    C.T_DISTURBANCE = 80;                      % disturbance segment
    C.T_RECOVERY    = 120;                     % recovery segment
    % T_STEADY_PRE + T_DISTURBANCE + T_RECOVERY = 300

    % --- Per-unit base values (do not modify) ---
    C.U_base     = 50.0;                                  % [V]
    C.I_base     = 10.0;                                  % [A]
    C.omega_base = 1500 * C.MOTOR_NOMINAL.p * 2*pi/60;    % ~= 628.32 rad/s

    % --- Noise parameters (do not modify) ---
    C.NOISE.voltage_jitter_std  = 0.5;     % [V]
    C.NOISE.voltage_jitter_freq = 200;     % [Hz]
    C.NOISE.current_meas_noise  = 0.003;   % [pu]

    % --- s1.2 Dataset sizes and perturbations ---
    C.DATASET_SIZES.train        = 2000;
    C.DATASET_SIZES.val          = 500;
    C.DATASET_SIZES.test_id      = 500;
    C.DATASET_SIZES.test_ood_mid = 500;
    C.DATASET_SIZES.test_ood_far = 500;

    C.PARAMETER_PERTURBATION.train        = 0.10;
    C.PARAMETER_PERTURBATION.val          = 0.10;
    C.PARAMETER_PERTURBATION.test_id      = 0.10;
    C.PARAMETER_PERTURBATION.test_ood_mid = 0.20;
    C.PARAMETER_PERTURBATION.test_ood_far = 0.30;

    % --- Per-split master seeds (do not modify) ---
    C.seed_map = struct('train', 1001, 'val', 2002, 'test_id', 3003, ...
                        'test_ood_mid', 4004, 'test_ood_far', 5005);
end
