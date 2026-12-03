function verify_dataset_v2(data, split_name, n_motor_expected, is_stress_bucket)
%VERIFY_DATASET_V2  Mandatory sanity checks for a v2 split (in-memory struct).
%
%   Runs on the struct returned by generate_dataset_v2. Failed asserts stop
%   generation. Uses ONLY base MATLAB (no Signal Processing / Statistics
%   Toolbox) so it runs on the same setup as the rest of the project.
%
%   Checks 1-9 are hard. The integral-LS identifiability gate (Check 10) is a
%   loud WARNING, not a hard stop: it is a new data-quality diagnostic and the
%   excitation design is still being finalised, so it prints per-parameter
%   relative errors + condition numbers and flags anything over threshold,
%   letting you decide whether to harden it after seeing real numbers.
%
%   is_stress_bucket (default false): for the +/-40% / +/-50% buckets the
%   open-loop fixed-voltage operating point can push |X| above 5; there it is
%   reported as a WARNING with the observed max instead of halting.

    if nargin < 4 || isempty(is_stress_bucket), is_stress_bucket = false; end

    C  = constants();
    DT = C.DT;
    U_base = C.U_base;  I_base = C.I_base;  omega_base = C.omega_base;
    PASS = '[OK]';

    fprintf('=== Verify %s ===\n', split_name);
    N = size(data.X_ref, 1);

    % ---- Check 1: shapes ----
    assert(isequal(size(data.X_ref),  [N, 300, 5]), 'X_ref shape mismatch');
    assert(isequal(size(data.X_diag), [N, 300, 5]), 'X_diag shape mismatch');
    assert(isequal(size(data.y),      [N, 2]),      'y shape mismatch');
    assert(numel(data.motor_id) == N,               'motor_id length mismatch');
    fprintf('  [1] Shapes OK (N=%d)\n', N);

    % ---- Check 2: value ranges ----
    assert(all(data.y(:) >= 0 & data.y(:) <= 1), 'y not in [0,1]');
    maxX = max(max(abs(data.X_ref(:))), max(abs(data.X_diag(:))));
    if maxX < 5
        fprintf('  [2] Value range OK (max|X|=%.3f, y in [0,1])\n', maxX);
    elseif is_stress_bucket
        fprintf('  [2] WARNING: max|X|=%.3f >= 5 (stress bucket; allowed). y in [0,1] OK\n', maxX);
    else
        error('|X|<5 violated: max|X|=%.3f', maxX);
    end

    % ---- Diagnostic: max|i_d| overall and within speed_ramp ----
    tref = data.X_ref(:,:,3);  tdg = data.X_diag(:,:,3);
    id_all = max(max(abs(tref(:))), max(abs(tdg(:))));
    srm = strcmp(data.disturbance_type, 'speed_ramp');
    tsr = data.X_ref(srm,:,3);
    id_sr = max(abs(tsr(:)));
    fprintf('  [i_d] max|i_d| = %.2f pu (all), %.2f pu (speed_ramp only)\n', id_all, id_sr);

    % ---- Check 3: heavy fault ratio (OR over the two channels) ~ 0.2 ----
    heavy_ratio = mean(data.y(:,1) > 0.5 | data.y(:,2) > 0.5);
    assert(abs(heavy_ratio - 0.2) < 0.07, ...
        sprintf('heavy ratio %.3f outside [0.13,0.27]', heavy_ratio));
    fprintf('  [3] Heavy fault ratio OK (%.3f)\n', heavy_ratio);

    % ---- Check 4: physics residual on X_ref (differential form, bug-detector) ----
    K = min(8, N);
    idxs = round(linspace(1, N, K));
    rd = zeros(K,1);  rq = zeros(K,1);
    for kk = 1:K
        i = idxs(kk);
        sample  = squeeze(data.X_ref(i, :, :));
        motor   = data.motor_params(i);
        u_d = double(sample(:,1))*U_base;  u_q = double(sample(:,2))*U_base;
        i_d = double(sample(:,3))*I_base;  i_q = double(sample(:,4))*I_base;
        w_e = double(sample(:,5))*omega_base;
        di_d = (i_d(3:end) - i_d(1:end-2)) / (2*DT);
        di_q = (i_q(3:end) - i_q(1:end-2)) / (2*DT);
        r_d = u_d(2:end-1) - motor.R_s*i_d(2:end-1) - motor.L_d*di_d ...
              + w_e(2:end-1).*motor.L_q.*i_q(2:end-1);
        r_q = u_q(2:end-1) - motor.R_s*i_q(2:end-1) - motor.L_q*di_q ...
              - w_e(2:end-1).*motor.L_d.*i_d(2:end-1) - w_e(2:end-1)*motor.psi_f;
        rd(kk) = mean(abs(r_d));  rq(kk) = mean(abs(r_q));
    end
    fprintf('  [4] Physics residual: mean|r_d|=%.4f V, mean|r_q|=%.4f V (expect ~0.6-1.1)\n', ...
        mean(rd), mean(rq));
    assert(mean(rd) < 5 && mean(rq) < 5, 'physics residual too large (simulation bug)');

    % ---- Check 5: disturbance quota (exact, +/-1) : 25/20/20/15/20 ----
    types        = {'speed_step', 'speed_ramp', 'load_step', 'load_ramp', 'voltage_step'};
    expected_pct = [25, 20, 20, 15, 20];
    n_total = N;
    exp_counts = [round(0.25*n_total), n_motor_expected, round(0.20*n_total), ...
                  round(0.15*n_total), round(0.20*n_total)];
    fprintf('  [5] Disturbance distribution:\n');
    for k = 1:5
        cnt = sum(strcmp(data.disturbance_type, types{k}));
        pct = 100 * cnt / n_total;
        fprintf('      %-13s: %4d (%.1f%%, expect %d%%)\n', types{k}, cnt, pct, expected_pct(k));
        assert(abs(cnt - exp_counts(k)) <= 1, ...
            sprintf('%s count %d off expected %d', types{k}, cnt, exp_counts(k)));
    end

    % ---- Check 6: motor-level grouping (each motor exactly 5 windows) ----
    um = unique(data.motor_id);
    wpm = arrayfun(@(mm) sum(data.motor_id == mm), um);
    fprintf('  [6] Motor grouping: N_motor=%d, windows/motor=%d..%d\n', ...
        numel(um), min(wpm), max(wpm));
    assert(numel(um) == n_motor_expected, 'unexpected N_motor');
    assert(min(wpm) == 5 && max(wpm) == 5, 'not exactly 5 windows per motor');

    % ---- Check 7: same motor_id => identical params ----
    for mm = um'
        mask = (data.motor_id == mm);
        for f = {'R_s','L_d','L_q','psi_f'}
            vals = [data.motor_params(mask).(f{1})];
            assert(numel(unique(vals)) == 1, ...
                sprintf('motor_id %d param %s not constant', mm, f{1}));
        end
    end
    fprintf('  [7] %s same motor_id => identical params\n', PASS);

    % ---- Check 8: every motor has >= 1 speed_ramp (L_d-carrying window) ----
    has_sr = arrayfun(@(mm) any(strcmp(data.disturbance_type(data.motor_id==mm), 'speed_ramp')), um);
    assert(all(has_sr), 'some motor has no speed_ramp window');
    fprintf('  [8] %s every motor has >=1 speed_ramp\n', PASS);

    % ---- Check 9: linear-ramp validation (jitter-robust, no toolbox) ----
    nsr = check_linear(data, 'speed_ramp', 5, omega_base, 50.0);   % omega channel
    nlr = check_linear(data, 'load_ramp',  2, U_base,      4.0);   % u_q channel
    fprintf('  [9] %s linear ramps OK (checked %d speed_ramp, %d load_ramp)\n', PASS, nsr, nlr);

    % ---- Check 10: integral-LS identifiability gate (WARNING, not halt) ----
    check_integral_identifiability(data, 60, 40, is_stress_bucket);

    fprintf('  %s %s passed all hard checks.\n\n', PASS, split_name);
end


% ========================================================================
function n_checked = check_linear(data, dtype, chan, scale, min_change_phys)
%CHECK_LINEAR  Verify the ramped channel is linear, robust to the 200 Hz
%   voltage jitter. Suppress jitter with movmean over ~1 jitter period
%   (51 samples = 10 kHz/200 Hz; base MATLAB), TRIM the movmean edge transient,
%   then check (a) the channel actually changed and (b) the trend is linear.
    idx = find(strcmp(data.disturbance_type, dtype));
    nmax = min(10, numel(idx));
    win  = 51;     % ~1 period of 200 Hz at 10 kHz
    trim = 40;     % drop movmean edge transient before fitting
    for k = 1:nmax
        i   = idx(k);
        sig = double(squeeze(data.X_ref(i, :, chan))) * scale;   % physical units
        sig = sig(:);
        sm  = movmean(sig, win);
        core = sm(trim+1 : end-trim);
        t    = (0:numel(core)-1)';
        p    = polyfit(t, core, 1);
        fit  = polyval(p, t);
        total_change = abs(p(1)) * (numel(sm) - 1);
        resid_rel    = std(core - fit) / max(max(core) - min(core), 1e-6);
        assert(total_change > min_change_phys, ...
            sprintf('%s sample %d: change %.2f too small (not a ramp)', dtype, i, total_change));
        assert(resid_rel < 0.03, ...
            sprintf('%s sample %d: de-jittered signal not linear (resid_rel %.3f)', dtype, i, resid_rel));
    end
    n_checked = nmax;
end


% ========================================================================
function check_integral_identifiability(data, n_single, n_multi, is_stress_bucket)
%CHECK_INTEGRAL_IDENTIFIABILITY  Strongest data-quality gate: solve the 4 motor
%   parameters from X_ref via the INTEGRAL form of the dq equations (u_q + u_d
%   stacked) using ordinary least squares -- the theoretical best identifier.
%   If LS cannot recover the params, the excitation is insufficient and a
%   network will do no better. Reports median relative error (% of nominal) and
%   design-matrix condition number for single-window and multi-window-joint
%   (per motor_id) solves. WARNING only -- does not halt generation.
%
%   Thresholds (from v3 guide): single R_s/L_q < 10%, L_d/psi < 5%;
%   multi all < 5%. Stress buckets only get an informational print.
    C  = constants();  DT = C.DT;
    Ub = C.U_base;  Ib = C.I_base;  Wb = C.omega_base;
    nom   = [C.MOTOR_NOMINAL.R_s, C.MOTOR_NOMINAL.L_q, C.MOTOR_NOMINAL.L_d, C.MOTOR_NOMINAL.psi_f];
    names = {'R_s','L_q','L_d','psi_f'};
    N  = size(data.X_ref, 1);

    % --- single-window ---
    nS   = min(n_single, N);
    idxS = round(linspace(1, N, nS));
    errS = zeros(nS, 4);  condS = zeros(nS, 1);
    for k = 1:nS
        i = idxS(k);
        [A, b] = integral_design(squeeze(data.X_ref(i, :, :)), DT, Ub, Ib, Wb);
        th = A \ b;
        tp = [data.motor_params(i).R_s, data.motor_params(i).L_q, ...
              data.motor_params(i).L_d, data.motor_params(i).psi_f];
        errS(k, :) = abs(th(:)' - tp) ./ nom * 100;
        sv = svd(A);  condS(k) = sv(1) / max(sv(end), 1e-12);
    end
    thrS = [10, 10, 5, 5];
    fprintf('  [10] integral-LS identifiability (X_ref, eps=0):\n');
    fprintf('       single-window (n=%d):\n', nS);
    print_stat_block(names, errS, thrS);
    fprintf('         cond: median=%.0f  p90=%.0f  bad(>1e5)=%.0f%%\n', ...
        median(condS), pctl(condS, 90), 100*mean(condS > 1e5));

    % --- multi-window joint (per motor_id) ---
    um = unique(data.motor_id);
    nM = min(n_multi, numel(um));
    errM = zeros(nM, 4);
    for k = 1:nM
        rows = find(data.motor_id == um(k));
        As = [];  bs = [];
        for r = rows'
            [A, b] = integral_design(squeeze(data.X_ref(r, :, :)), DT, Ub, Ib, Wb);
            As = [As; A];  bs = [bs; b]; %#ok<AGROW>
        end
        th = As \ bs;
        tp = [data.motor_params(rows(1)).R_s, data.motor_params(rows(1)).L_q, ...
              data.motor_params(rows(1)).L_d, data.motor_params(rows(1)).psi_f];
        errM(k, :) = abs(th(:)' - tp) ./ nom * 100;
    end
    thrM = [5, 5, 5, 5];
    fprintf('       multi-window joint (n_motor=%d):\n', nM);
    print_stat_block(names, errM, thrM);

    if is_stress_bucket
        fprintf('       (stress bucket: thresholds informational only)\n');
    end
end


function print_stat_block(names, err, thr)
%PRINT_STAT_BLOCK  Report median, mean AND p90 of the per-sample relative
%   error for each parameter. median alone can hide a heavy tail (a few
%   badly-conditioned windows), so mean and p90 are printed to expose it.
%   '!' flags a parameter whose MEAN exceeds threshold (the honest gate).
    med = median(err, 1);
    avg = mean(err, 1);
    p90 = zeros(1, size(err,2));
    for j = 1:size(err,2), p90(j) = pctl(err(:,j), 90); end
    for j = 1:numel(names)
        mark = ' ';
        if avg(j) >= thr(j), mark = '  <-- MEAN over threshold'; end
        fprintf('         %-6s: median=%.2f%%  mean=%.2f%%  p90=%.2f%%  (thr<%g%%)%s\n', ...
            names{j}, med(j), avg(j), p90(j), thr(j), mark);
    end
end


function [A, b] = integral_design(x, DT, Ub, Ib, Wb)
%INTEGRAL_DESIGN  Stack the integral form of the u_q and u_d equations.
%   Columns map to [R_s, L_q, L_d, psi_f].
    u_d = double(x(:,1))*Ub;  u_q = double(x(:,2))*Ub;
    i_d = double(x(:,3))*Ib;  i_q = double(x(:,4))*Ib;  w = double(x(:,5))*Wb;
    cum = @(v) cumsum(v) * DT;
    % u_q: int u_q = R_s*int i_q + L_q*(i_q-i_q0) + L_d*int(w*i_d) + psi*int w
    Aq = [cum(i_q), i_q - i_q(1), cum(w.*i_d), cum(w)];
    bq = cum(u_q);
    % u_d: int u_d = R_s*int i_d + L_d*(i_d-i_d0) - L_q*int(w*i_q)   (psi: 0)
    Ad = [cum(i_d), -cum(w.*i_q), i_d - i_d(1), zeros(numel(i_d),1)];
    bd = cum(u_d);
    A = [Aq; Ad];  b = [bq; bd];
end


function q = pctl(x, p)
%PCTL  Toolbox-free percentile (nearest-rank).
    xs = sort(x(:));
    q  = xs(max(1, min(numel(xs), ceil(p/100 * numel(xs)))));
end
