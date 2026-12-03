function revalidate_v2()
%REVALIDATE_V2  Re-run verify_dataset_v2 on the ALREADY-GENERATED .mat files in
%   matlab_data_v2/ -- no regeneration. Use this after updating verify logic
%   (e.g. to report mean/p90) so you don't have to re-simulate. Writes
%   verify_log_v2_revalidate.txt next to the data.
    outdir = fullfile(pwd, 'matlab_data_v2');
    names  = {'train_v2','val_v2','test_id_v2','test_ood_mid_v2', ...
              'test_ood_far_v2','test_ood_xtm_v2','test_ood_ext_v2'};
    nmot   = [600, 100, 100, 100, 100, 100, 100];
    stress = [false,false,false,false,false,true, true];

    diary(fullfile(outdir, 'verify_log_v2_revalidate.txt')); diary on;
    fprintf('==== revalidate_v2 : re-verify existing .mat (mean/p90 added) ====\n');
    for k = 1:numel(names)
        f = fullfile(outdir, [names{k} '.mat']);
        S = load(f);                 % fields: X_ref,X_diag,y,motor_params,disturbance_type,motor_id
        fprintf('\n========== %s ==========\n', names{k});
        verify_dataset_v2(S, names{k}, nmot(k), stress(k));
    end
    fprintf('\n==== revalidate done ====\n');
    diary off;
end
