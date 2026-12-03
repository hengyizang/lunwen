function data = generate_test_coupled(n_motor, param_perturbation, base_seed)
%GENERATE_TEST_COUPLED  A dedicated COUPLED-FAULT test split: every X_diag
%   window has BOTH faults significant simultaneously, eps_R in [0.2,0.5] AND
%   eps_psi in [0.2,0.5]. Answers the reviewer question "what about coupled
%   faults?" (H5). Everything else matches generate_dataset_v2 exactly (motor
%   grouping, 5 working conditions, exact quota, locked speed_ramp, same RNG
%   structure, X_ref/X_diag pairing, motor_id). Only the fault SAMPLING RANGE
%   differs from generate_dataset_v2 (which draws eps independently and allows
%   light/zero faults).
%
%   Default operating range: param_perturbation = 0.10 (in-distribution motor
%   params, like test_id) so the split isolates COUPLED-FAULT difficulty rather
%   than mixing it with OOD motor-parameter shift. Use a larger value if a
%   coupled-fault-under-OOD split is also wanted.
%
%   Produces the standard v2 fields; verify with verify_dataset_v2 (the heavy-
%   fault-ratio check will read ~1.0, which is expected and reported, not fatal,
%   since the tolerance-scaled check is warning-only).

    if nargin < 1 || isempty(n_motor),            n_motor = 100;  end
    if nargin < 2 || isempty(param_perturbation), param_perturbation = 0.10; end
    if nargin < 3 || isempty(base_seed),          base_seed = 8008; end

    C        = constants();
    MN       = C.MOTOR_NOMINAL;
    T_WINDOW = C.T_WINDOW;
    n_total  = n_motor * 5;

    dtypes = assign_disturbances_coupled(n_motor, base_seed);

    X_ref  = zeros(n_total, T_WINDOW, 5, 'single');
    X_diag = zeros(n_total, T_WINDOW, 5, 'single');
    y      = zeros(n_total, 2, 'single');
    motor_params = repmat(struct('R_s',0,'L_d',0,'L_q',0,'psi_f',0), n_total, 1);
    disturbance_type = cell(n_total, 1);
    motor_id = zeros(n_total, 1, 'int32');

    fprintf('Generating test_coupled (%d motors x 5 = %d windows, +/-%d%%, BOTH eps in [0.2,0.5])...\n', ...
            n_motor, n_total, round(param_perturbation*100));

    s = 0;
    for m = 1:n_motor
        rs = RandStream('mt19937ar', 'Seed', base_seed + m);
        motor.R_s   = MN.R_s   * (1 + (-param_perturbation + 2*param_perturbation*rand(rs)));
        motor.L_d   = MN.L_d   * (1 + (-param_perturbation + 2*param_perturbation*rand(rs)));
        motor.L_q   = MN.L_q   * (1 + (-param_perturbation + 2*param_perturbation*rand(rs)));
        motor.psi_f = MN.psi_f * (1 + (-param_perturbation + 2*param_perturbation*rand(rs)));

        for w = 1:5
            s = s + 1;
            dname = dtypes{s};

            % --- COUPLED fault: BOTH eps forced significant in [0.2, 0.5] ---
            rf = RandStream('mt19937ar', 'Seed', base_seed + 2000000 + s);
            eps_R   = 0.2 + 0.3 * rand(rf);
            eps_psi = 0.2 + 0.3 * rand(rf);

            rc = RandStream('mt19937ar', 'Seed', base_seed + 1000000 + s);
            switch dname
                case 'speed_step',   [u_d_f,u_q_f,w_f] = make_speed_step(rc);
                case 'speed_ramp',   [u_d_f,u_q_f,w_f] = make_speed_ramp(rc);
                case 'load_step',    [u_d_f,u_q_f,w_f] = make_load_step(rc);
                case 'load_ramp',    [u_d_f,u_q_f,w_f] = make_load_ramp(rc);
                case 'voltage_step', [u_d_f,u_q_f,w_f] = make_voltage_step(rc);
                otherwise, error('unknown disturbance type: %s', dname);
            end

            rn_ref  = RandStream('mt19937ar', 'Seed', base_seed + 3000000 + s);
            rn_diag = RandStream('mt19937ar', 'Seed', base_seed + 4000000 + s);
            X_ref_i  = simulate_window(motor, [0,0],           u_d_f,u_q_f,w_f, rn_ref);
            X_diag_i = simulate_window(motor, [eps_R,eps_psi], u_d_f,u_q_f,w_f, rn_diag);

            X_ref(s,:,:)  = reshape(normalize_to_pu(X_ref_i,  C), 1, T_WINDOW, 5);
            X_diag(s,:,:) = reshape(normalize_to_pu(X_diag_i, C), 1, T_WINDOW, 5);
            y(s,:) = [eps_R, eps_psi];
            motor_params(s) = motor;
            disturbance_type{s} = dname;
            motor_id(s) = int32(m);
        end
        if mod(m,100)==0, fprintf('  %d/%d motors done\n', m, n_motor); end
    end

    data = struct('X_ref',X_ref,'X_diag',X_diag,'y',y,'motor_params',motor_params, ...
                  'disturbance_type',{disturbance_type},'motor_id',motor_id);
end

function dtypes = assign_disturbances_coupled(n_motor, base_seed)
    n_total = n_motor*5;
    rq = RandStream('mt19937ar','Seed', base_seed + 9000000);
    other_names = {'speed_step','load_step','load_ramp','voltage_step'};
    other_frac  = [0.25,0.20,0.15,0.20];
    counts = round(other_frac*n_total); target = 4*n_motor;
    [~,order]=sort(other_frac,'descend'); idx=1;
    while sum(counts)~=target
        j=order(mod(idx-1,numel(order))+1); counts(j)=counts(j)+sign(target-sum(counts)); idx=idx+1;
    end
    pool=cell(target,1); pos=0;
    for k=1:numel(other_names), for r=1:counts(k), pos=pos+1; pool{pos}=other_names{k}; end, end
    pool=pool(randperm(rq,target));
    dtypes=cell(n_total,1); pp=0;
    for m=1:n_motor
        slot0=(m-1)*5; lockslot=randi(rq,5);
        for j=1:5
            if j==lockslot, dtypes{slot0+j}='speed_ramp';
            else pp=pp+1; dtypes{slot0+j}=pool{pp}; end
        end
    end
end

function X_pu = normalize_to_pu(X_phys, C)
    X_pu = X_phys;
    X_pu(:,1)=X_phys(:,1)/C.U_base; X_pu(:,2)=X_phys(:,2)/C.U_base;
    X_pu(:,3)=X_phys(:,3)/C.I_base; X_pu(:,4)=X_phys(:,4)/C.I_base;
    X_pu(:,5)=X_phys(:,5)/C.omega_base;
end
