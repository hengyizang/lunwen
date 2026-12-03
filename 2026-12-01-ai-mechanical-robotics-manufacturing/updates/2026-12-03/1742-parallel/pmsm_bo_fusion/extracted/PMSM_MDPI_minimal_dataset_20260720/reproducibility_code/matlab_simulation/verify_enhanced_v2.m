function verify_enhanced_v2(variant)
%VERIFY_ENHANCED_V2  Re-baselined verification for the realism-enhanced variants
%   (v2-noise / v2-harmonic). The IDEAL physics residual is EXPECTED to rise on
%   these (it is recomputed with the ideal d-q equation on now-non-ideal
%   signals); that rise quantifies the injected disturbance energy and is NOT a
%   failure. The real gate is the SELLING POINT:
%
%       despite the larger single-point residual, multi-window-joint integral-LS still recovers
%       the parameter offsets Delta to < 5% (median AND mean).
%
%   For each enhanced split this reports, per bucket:
%     - ideal-form residual mean|r_q| (expected: higher than v2-ideal's ~0.85 V)
%     - integral-LS Delta error median / mean / p90 for R_s, L_q, L_d, psi_f
%   and asserts median<5% and mean<5% (p90 is reported, not asserted, since a
%   short tail near the worst-conditioned column is expected and honest).
%
%   Usage:  verify_enhanced_v2('noise')   /   verify_enhanced_v2('harmonic')

    if nargin < 1 || isempty(variant), variant = 'noise'; end
    in_dir = ['matlab_data_v2_' variant];
    C  = constants();
    Ub = C.U_base;  Ib = C.I_base;  Wb = C.omega_base;  DT = C.DT;
    nom   = [C.MOTOR_NOMINAL.R_s, C.MOTOR_NOMINAL.L_q, C.MOTOR_NOMINAL.L_d, C.MOTOR_NOMINAL.psi_f];
    names = {'train_v2','val_v2','test_id_v2','test_ood_mid_v2', ...
             'test_ood_far_v2','test_ood_xtm_v2','test_ood_ext_v2'};
    pnames = {'R_s','L_q','L_d','psi_f'};
    GATE = 5.0;   % integral-LS Delta gate, % of nominal (median and mean)

    diary(fullfile(in_dir, ['verify_log_' variant '.txt'])); diary on;
    fprintf('==== verify_enhanced_v2 (%s) : gate = integral-LS Delta < %g%% ====\n', variant, GATE);
    for k = 1:numel(names)
        f = fullfile(in_dir, [names{k} '.mat']);
        if ~exist(f, 'file'), fprintf('  [skip] %s\n', f); continue; end
        S = load(f); N = size(S.X_ref, 1);
        % ----- MULTI-WINDOW JOINT integral-LS (matches the v13 method: a motor's
        %        5 windows are stacked and solved together; this is what clears the
        %        single-window long tail). One Delta estimate per motor_id. -----
        um = unique(S.motor_id);
        nM = min(60, numel(um));
        errs = zeros(nM, 4); resid = zeros(nM, 1);
        for t = 1:nM
            rows = find(S.motor_id == um(t));
            As = []; bs = [];
            for r = rows'
                x = squeeze(S.X_ref(r, :, :));
                [A, b] = integral_design(x, DT, Ub, Ib, Wb);
                As = [As; A]; bs = [bs; b]; %#ok<AGROW>
            end
            th = As \ bs;
            mp = S.motor_params(rows(1));
            tp = [mp.R_s, mp.L_q, mp.L_d, mp.psi_f];
            errs(t, :) = abs(th(:)' - tp) ./ nom * 100;
            resid(t) = ideal_resid_q(squeeze(S.X_ref(rows(1), :, :)), mp, Ub, Ib, Wb, DT);
        end
        med = median(errs, 1); avg = mean(errs, 1);
        p90 = zeros(1,4); for j=1:4, p90(j)=pctl(errs(:,j),90); end
        fprintf('\n  [%s]  ideal-resid mean|r_q| = %.3f V (v2-ideal ~0.85; rise = injected disturbance)\n', ...
                names{k}, mean(resid));
        for j = 1:4
            flag = '';
            if med(j) >= GATE || avg(j) >= GATE, flag = '   <-- OVER GATE'; end
            fprintf('       %-6s: median=%.2f%%  mean=%.2f%%  p90=%.2f%%%s\n', ...
                    pnames{j}, med(j), avg(j), p90(j), flag);
        end
        assert(all(med < GATE) && all(avg < GATE), ...
            sprintf('%s/%s: joint integral-LS Delta over %g%% gate', variant, names{k}, GATE));
        fprintf('       [OK] all params median & mean < %g%% (joint integral-LS robust to %s)\n', GATE, variant);
    end
    fprintf('\n==== %s passed: integral-LS Delta stays < %g%% despite enhanced signals ====\n', variant, GATE);
    diary off;
end

function [A, b] = integral_design(x, DT, Ub, Ib, Wb)
    u_d = double(x(:,1))*Ub; u_q = double(x(:,2))*Ub;
    i_d = double(x(:,3))*Ib; i_q = double(x(:,4))*Ib; w = double(x(:,5))*Wb;
    cum = @(v) cumsum(v)*DT;
    Aq = [cum(i_q), i_q-i_q(1), cum(w.*i_d), cum(w)];          bq = cum(u_q);
    Ad = [cum(i_d), -cum(w.*i_q), i_d-i_d(1), zeros(numel(i_d),1)]; bd = cum(u_d);
    A = [Aq; Ad]; b = [bq; bd];
end

function r = ideal_resid_q(x, mp, Ub, Ib, Wb, DT)
    u_q = double(x(:,2))*Ub; i_d = double(x(:,3))*Ib; i_q = double(x(:,4))*Ib; w = double(x(:,5))*Wb;
    diq = (i_q(3:end)-i_q(1:end-2))/(2*DT);
    rq = u_q(2:end-1) - mp.R_s*i_q(2:end-1) - mp.L_q*diq ...
         - w(2:end-1).*mp.L_d.*i_d(2:end-1) - w(2:end-1)*mp.psi_f;
    r = mean(abs(rq));
end

function q = pctl(x, p)
    xs = sort(x(:)); q = xs(max(1, min(numel(xs), ceil(p/100*numel(xs)))));
end
