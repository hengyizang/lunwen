function data = generate_dataset_v2_full(split_name, n_motor, param_perturbation, base_seed, opts)
%GENERATE_DATASET_V2_FULL  Same skeleton as generate_dataset_v2 (motor grouping,
%   5 working conditions, exact quota, locked speed_ramp, identical RNG seeding),
%   but simulates through SIMULATE_WINDOW_FULL with structural non-ideal factors
%   controlled by `opts`:
%       opts.sat_kd, opts.sat_kq   magnetic saturation strength (0 = off)
%       opts.L_dq                  cross-coupling inductance [H] (0 = off)
%       opts.R_c                   iron-loss parallel resistance [Ohm] (Inf = off)
%
%   INPUT-SIDE alignment with v2-ideal is EXACT: same motor params, same fault
%   eps, same drive functions, same seeds. The current trajectories necessarily
%   differ (that difference IS the non-ideal effect). With opts empty/all-off,
%   this reproduces v2-ideal bit-for-bit.
%
%   Fault injection unchanged: R_s=R0(1+eps_R), psi_f=psi0(1-eps_psi).

    if nargin < 5, opts = struct(); end
    C        = constants();
    MN       = C.MOTOR_NOMINAL;
    T_WINDOW = C.T_WINDOW;
    n_total  = n_motor * 5;

    dtypes = assign_disturbances_full(n_motor, base_seed);

    X_ref  = zeros(n_total, T_WINDOW, 5, 'single');
    X_diag = zeros(n_total, T_WINDOW, 5, 'single');
    y      = zeros(n_total, 2, 'single');
    motor_params = repmat(struct('R_s',0,'L_d',0,'L_q',0,'psi_f',0), n_total, 1);
    disturbance_type = cell(n_total, 1);
    motor_id = zeros(n_total, 1, 'int32');

    fprintf('Generating %s FULL (%d motors x 5 = %d windows, +/-%d%%) opts: sat=[%.2f %.2f] Ldq=%.2e Rc=%.1f\n', ...
        split_name, n_motor, n_total, round(param_perturbation*100), ...
        getf(opts,'sat_kd',0), getf(opts,'sat_kq',0), getf(opts,'L_dq',0), getf(opts,'R_c',Inf));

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
            rf = RandStream('mt19937ar', 'Seed', base_seed + 2000000 + s);
            if rand(rf) < 0.2
                eps_R = 0.5 + 0.5*rand(rf); eps_psi = 0.5 + 0.5*rand(rf);
            else
                eps_R = 0.5*rand(rf); eps_psi = 0.5*rand(rf);
            end
            if rand(rf) < 0.1, eps_R = 0; end
            if rand(rf) < 0.1, eps_psi = 0; end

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
            X_ref_i  = simulate_window_full(motor, [0,0],           u_d_f,u_q_f,w_f, rn_ref,  opts);
            X_diag_i = simulate_window_full(motor, [eps_R,eps_psi], u_d_f,u_q_f,w_f, rn_diag, opts);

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

function v = getf(s,f,d), if isfield(s,f), v=s.(f); else v=d; end, end

function dtypes = assign_disturbances_full(n_motor, base_seed)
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
