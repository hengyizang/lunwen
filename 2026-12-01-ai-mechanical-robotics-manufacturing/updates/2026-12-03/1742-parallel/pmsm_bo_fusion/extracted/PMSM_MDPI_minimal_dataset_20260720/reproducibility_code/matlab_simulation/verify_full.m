function verify_full(factor_mode)
%VERIFY_FULL  Honest, no-pass/fail report of integral-LS Delta degradation on a
%   v2-full variant. Per the guidance: this version's PURPOSE is to measure how
%   far the method degrades under structural non-ideal factors, NOT to pass a
%   gate. Reports multi-window-joint integral-LS Delta (median/mean/p90) per
%   split, plus the ideal-form residual (expected to be large).
%
%   Usage:  verify_full('full')  /  ('sat') / ('satlo') / ('cross') / ('iron')

    if nargin < 1 || isempty(factor_mode), factor_mode = 'full'; end
    sfx = ''; if ~strcmp(factor_mode,'full'), sfx = ['_' factor_mode]; end
    in_dir = ['matlab_data_v2_full' sfx];

    C = constants(); Ub=C.U_base; Ib=C.I_base; Wb=C.omega_base; DT=C.DT;
    nom = [C.MOTOR_NOMINAL.R_s, C.MOTOR_NOMINAL.L_q, C.MOTOR_NOMINAL.L_d, C.MOTOR_NOMINAL.psi_f];
    names = {'train_v2','val_v2','test_id_v2','test_ood_mid_v2', ...
             'test_ood_far_v2','test_ood_xtm_v2','test_ood_ext_v2'};
    pn = {'R_s','L_q','L_d','psi_f'};

    diary(fullfile(in_dir, ['verify_log_full' sfx '.txt'])); diary on;
    fprintf('==== verify_full mode=%s : HONEST degradation report (no pass/fail) ====\n', factor_mode);
    fprintf('     (integral-LS assumes constant-parameter linear d-q; structural\n');
    fprintf('      factors break that assumption -- degradation here IS the result.)\n');
    for k = 1:numel(names)
        f = fullfile(in_dir, [names{k} '.mat']);
        if ~exist(f,'file'), fprintf('  [skip] %s\n', f); continue; end
        S = load(f);
        um = unique(S.motor_id); nM = min(60, numel(um));
        errs = zeros(nM,4); resid = zeros(nM,1);
        for t = 1:nM
            rows = find(S.motor_id==um(t)); As=[]; bs=[];
            for r = rows'
                x = squeeze(S.X_ref(r,:,:));
                [A,b] = idesign(x, DT, Ub, Ib, Wb);
                As=[As;A]; bs=[bs;b];
            end
            th = As \ bs;
            mp = S.motor_params(rows(1));
            errs(t,:) = abs(th(:)' - [mp.R_s,mp.L_q,mp.L_d,mp.psi_f]) ./ nom * 100;
            resid(t) = iresid(squeeze(S.X_ref(rows(1),:,:)), mp, Ub,Ib,Wb,DT);
        end
        md=median(errs,1); av=mean(errs,1);
        p90=zeros(1,4); for j=1:4, p90(j)=pctl(errs(:,j),90); end
        fprintf('\n  [%s]  ideal-resid mean|r_q| = %.3f V\n', names{k}, mean(resid));
        for j=1:4
            fprintf('       %-6s: median=%6.2f%%  mean=%6.2f%%  p90=%6.2f%%\n', pn{j}, md(j), av(j), p90(j));
        end
    end
    fprintf('\n==== mode=%s report complete (interpret, do not gate) ====\n', factor_mode);
    diary off;
end

function [A,b]=idesign(x,DT,Ub,Ib,Wb)
    ud=double(x(:,1))*Ub; uq=double(x(:,2))*Ub; id=double(x(:,3))*Ib; iq=double(x(:,4))*Ib; w=double(x(:,5))*Wb;
    cum=@(v) cumsum(v)*DT;
    A=[[cum(iq), iq-iq(1), cum(w.*id), cum(w)]; [cum(id), -cum(w.*iq), id-id(1), zeros(numel(id),1)]];
    b=[cum(uq); cum(ud)];
end
function r=iresid(x,mp,Ub,Ib,Wb,DT)
    uq=double(x(:,2))*Ub; id=double(x(:,3))*Ib; iq=double(x(:,4))*Ib; w=double(x(:,5))*Wb;
    diq=(iq(3:end)-iq(1:end-2))/(2*DT);
    rq=uq(2:end-1)-mp.R_s*iq(2:end-1)-mp.L_q*diq-w(2:end-1).*mp.L_d.*id(2:end-1)-w(2:end-1)*mp.psi_f;
    r=mean(abs(rq));
end
function q=pctl(x,p), xs=sort(x(:)); q=xs(max(1,min(numel(xs),ceil(p/100*numel(xs))))); end
