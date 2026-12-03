function main_v2(mode)
%MAIN_V2  One-click entry: generate + verify the 7 v2 splits with motor-level
%   grouping into ./matlab_data_v2/.
%
%   Usage:
%     main_v2            % full run (train 600 motors, others 100)
%     main_v2('sanity')  % small run (train 40 motors, others 20) for the
%                        % round-trip sanity check before committing to a full run
%
%   Output: matlab_data_v2/<split>.mat (-v7.3) + verify_log_v2[_sanity].txt
%   The original matlab_data/ and constants.m are left untouched. Per-split
%   master seeds are defined here (the original C.seed_map only covers v1's
%   five splits), so constants.m needs no edit.

    if nargin < 1 || isempty(mode), mode = 'full'; end

    names  = {'train_v2','val_v2','test_id_v2','test_ood_mid_v2', ...
              'test_ood_far_v2','test_ood_xtm_v2','test_ood_ext_v2'};
    dmax   = [0.10, 0.10, 0.10, 0.20, 0.30, 0.40, 0.50];
    seeds  = [1001, 2002, 3003, 4004, 5005, 6006, 7007];   % per-split masters
    stress = [false,false,false,false,false,true, true];   % +/-40% , +/-50%

    switch lower(mode)
        case 'sanity'
            n_motor = [40, 20, 20, 20, 20, 20, 20];
            logname = 'verify_log_v2_sanity.txt';
        case 'full'
            n_motor = [600, 100, 100, 100, 100, 100, 100];
            logname = 'verify_log_v2.txt';
        otherwise
            error('mode must be ''full'' or ''sanity''');
    end

    outdir = fullfile(pwd, 'matlab_data_v2');
    if ~exist(outdir, 'dir'), mkdir(outdir); end

    diary(fullfile(outdir, logname)); diary on;
    fprintf('==== main_v2 (%s) : %d splits ====\n', mode, numel(names));
    t_all = tic;

    for k = 1:numel(names)
        fprintf('\n========== Generating %s (delta_max=%.2f) ==========\n', names{k}, dmax(k));
        t0 = tic;
        data = generate_dataset_v2(names{k}, n_motor(k), dmax(k), seeds(k));
        verify_dataset_v2(data, names{k}, n_motor(k), stress(k));
        save(fullfile(outdir, [names{k} '.mat']), '-struct', 'data', '-v7.3');
        fprintf('  Saved %s.mat (%.1f s)\n', names{k}, toc(t0));
    end

    fprintf('\n==== %s ALL %d splits done in %.1f s ====\n', char(9989), numel(names), toc(t_all));
    diary off;
end
