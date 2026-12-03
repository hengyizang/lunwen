function verify_harmonic_spectrum(harmonic_dir, ideal_dir, split)
%VERIFY_HARMONIC_SPECTRUM  Prove the injected inverter harmonics land at the
%   6th and 12th dq harmonics (i.e. they were injected in abc and Park-
%   transformed, NOT written directly as 5th/7th in dq). Compares the harmonic
%   variant against the frozen ideal and reports the dq spectrum of the
%   *difference* (= the injected harmonic content) as a function of harmonic
%   order of the electrical fundamental.
%
%   Picks windows with (near-)constant omega_e so the order axis is well-defined
%   (speed_step / load_step / voltage_step at their steady operating point).
%
%   Usage:
%     verify_harmonic_spectrum   % defaults: matlab_data_v2_harmonic vs matlab_data_v2, test_id_v2
%     verify_harmonic_spectrum('matlab_data_v2_harmonic','matlab_data_v2','test_ood_far_v2')

    if nargin < 1 || isempty(harmonic_dir), harmonic_dir = 'matlab_data_v2_harmonic'; end
    if nargin < 2 || isempty(ideal_dir),    ideal_dir    = 'matlab_data_v2'; end
    if nargin < 3 || isempty(split),        split        = 'test_id_v2'; end

    C  = constants(); Ub = C.U_base; Wb = C.omega_base; DT = C.DT; T = C.T_WINDOW;

    H = load(fullfile(harmonic_dir, [split '.mat']));
    I = load(fullfile(ideal_dir,    [split '.mat']));

    % choose windows whose omega_e is essentially constant (clean order axis)
    w_all = squeeze(double(I.X_ref(:,:,5))) * Wb;            % (N,T) physical rad/s
    wstd  = std(w_all, 0, 2) ./ max(mean(w_all,2), 1);
    cand  = find(wstd < 0.02);                               % near-constant speed
    if isempty(cand), cand = (1:size(I.X_ref,1))'; end
    nuse = min(40, numel(cand));
    cand = cand(round(linspace(1, numel(cand), nuse)));

    % accumulate the order spectrum of the harmonic DIFFERENCE on u_q
    acc = zeros(floor(T/2), 1); fe_acc = 0;
    for idx = cand'
        we_mean = mean(w_all(idx,:));
        duq = (double(H.X_ref(idx,:,2)) - double(I.X_ref(idx,:,2)))' * Ub;  % injected harmonic on u_q [V]
        duq = duq - mean(duq);
        S = abs(fft(duq)); S = S(1:floor(T/2));
        acc = acc + S; fe_acc = fe_acc + we_mean/(2*pi);
    end
    f  = (0:floor(T/2)-1)' / (T*DT);          % Hz
    fe = fe_acc / nuse;                        % mean electrical fundamental [Hz]
    order = f / fe;                            % harmonic order of fundamental

    % report energy in order-bands around 6 and 12 vs the (forbidden) 5 and 7
    band = @(o) sum(acc(order >= o-0.6 & order <= o+0.6));
    e5  = band(5);  e6 = band(6);  e7 = band(7);  e11 = band(11); e12 = band(12); e13 = band(13);
    fprintf('\n=== Harmonic spectrum check: %s (n=%d const-speed windows, fe~%.0f Hz) ===\n', split, nuse, fe);
    fprintf('  energy near order  5 : %8.1f\n', e5);
    fprintf('  energy near order  6 : %8.1f   <-- expected PEAK (5&7 fold here)\n', e6);
    fprintf('  energy near order  7 : %8.1f\n', e7);
    fprintf('  energy near order 11 : %8.1f\n', e11);
    fprintf('  energy near order 12 : %8.1f   <-- expected PEAK (11&13 fold here)\n', e12);
    fprintf('  energy near order 13 : %8.1f\n', e13);
    pass = (e6 > 3*max(e5,e7)) && (e12 > 3*max(e11,e13));
    if pass
        fprintf('  [OK] dominant energy at 6th & 12th, NOT 5th/7th -> abc->dq injection CONFIRMED\n');
    else
        fprintf('  [WARN] expected dominant 6th/12th; inspect (short-window FFT leakage can blur orders)\n');
    end
end
