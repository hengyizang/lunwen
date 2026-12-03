function verify_coupled(data, n_motor_expected)
%VERIFY_COUPLED  Verification tailored to the coupled-fault split. Does NOT use
%   verify_dataset_v2's Check 3 (heavy-fault-ratio ~0.2), which is inapplicable
%   here: by design every window has BOTH eps in [0.2,0.5] (mid-strength dual
%   fault), so the "eps>0.5" heavy ratio is ~0 and must not gate. Runs the
%   shape/range/grouping checks and the integral-LS identifiability gate on
%   X_ref (which must still hold: the healthy reference is fault-free regardless
%   of the diagnostic faults).

    C  = constants(); DT=C.DT; Ub=C.U_base; Ib=C.I_base; Wb=C.omega_base;
    nom = [C.MOTOR_NOMINAL.R_s, C.MOTOR_NOMINAL.L_q, C.MOTOR_NOMINAL.L_d, C.MOTOR_NOMINAL.psi_f];
    N = size(data.X_ref,1);
    fprintf('=== Verify test_coupled_v2 ===\n');

    % shapes / ranges
    assert(isequal(size(data.X_ref),[N,300,5]) && isequal(size(data.X_diag),[N,300,5]), 'shape');
    assert(all(data.y(:)>=0 & data.y(:)<=1), 'y range');
    fprintf('  [1] Shapes OK (N=%d)\n', N);

    % coupled-fault property: BOTH eps in [0.2,0.5]
    both = mean(data.y(:,1)>=0.2 & data.y(:,1)<=0.5 & data.y(:,2)>=0.2 & data.y(:,2)<=0.5);
    fprintf('  [2] Coupled-fault property: both eps in [0.2,0.5] for %.0f%% of windows\n', 100*both);
    assert(both > 0.99, 'coupled property violated');

    % grouping
    um=unique(data.motor_id);
    assert(numel(um)==n_motor_expected, 'motor count');
    cnt=arrayfun(@(m) sum(data.motor_id==m), um);
    assert(all(cnt==5), 'windows/motor');
    fprintf('  [3] Motor grouping OK (n_motor=%d, 5 windows each)\n', numel(um));

    % integral-LS identifiability on X_ref (healthy ref must still be clean)
    nS=min(60,N); idxs=round(linspace(1,N,nS)); errS=zeros(nS,4);
    for t=1:nS
        x=squeeze(data.X_ref(idxs(t),:,:)); [A,b]=idz(x,DT,Ub,Ib,Wb); th=A\b;
        mp=data.motor_params(idxs(t));
        errS(t,:)=abs(th(:)'-[mp.R_s,mp.L_q,mp.L_d,mp.psi_f])./nom*100;
    end
    % multi-window joint
    nM=min(60,numel(um)); errM=zeros(nM,4);
    for t=1:nM
        rows=find(data.motor_id==um(t)); As=[];bs=[];
        for r=rows', x=squeeze(data.X_ref(r,:,:)); [A,b]=idz(x,DT,Ub,Ib,Wb); As=[As;A];bs=[bs;b]; end
        th=As\bs; mp=data.motor_params(rows(1));
        errM(t,:)=abs(th(:)'-[mp.R_s,mp.L_q,mp.L_d,mp.psi_f])./nom*100;
    end
    pn={'R_s','L_q','L_d','psi_f'};
    fprintf('  [4] integral-LS identifiability (X_ref):\n');
    sm=median(errS,1); sa=mean(errS,1);
    mm=median(errM,1); ma=mean(errM,1);
    for j=1:4, fprintf('       single  %-6s median=%.2f%% mean=%.2f%%\n', pn{j}, sm(j), sa(j)); end
    for j=1:4, fprintf('       joint   %-6s median=%.2f%% mean=%.2f%%\n', pn{j}, mm(j), ma(j)); end
    assert(all(mm<5) && all(ma<5), 'joint integral-LS over 5%% on coupled X_ref');
    fprintf('  [OK] test_coupled_v2 passed (joint integral-LS < 5%% on X_ref)\n');
end

function [A,b]=idz(x,DT,Ub,Ib,Wb)
    ud=double(x(:,1))*Ub;uq=double(x(:,2))*Ub;id=double(x(:,3))*Ib;iq=double(x(:,4))*Ib;w=double(x(:,5))*Wb;
    cum=@(v)cumsum(v)*DT;
    A=[[cum(iq),iq-iq(1),cum(w.*id),cum(w)];[cum(id),-cum(w.*iq),id-id(1),zeros(numel(id),1)]];
    b=[cum(uq);cum(ud)];
end
