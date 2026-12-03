function main()
%MAIN  One-click entry point: generate and verify all 5 dataset splits.
%   Output goes to ./matlab_data/{train,val,test_id,test_ood_mid,test_ood_far}.mat
%   plus verify_log.txt (full console transcript via diary).
    splits = {'train', 'val', 'test_id', 'test_ood_mid', 'test_ood_far'};
    n_samples = struct('train', 2000, 'val', 500, 'test_id', 500, ...
                       'test_ood_mid', 500, 'test_ood_far', 500);
    perturbations = struct('train', 0.10, 'val', 0.10, 'test_id', 0.10, ...
                           'test_ood_mid', 0.20, 'test_ood_far', 0.30);

    output_dir = fullfile(pwd, 'matlab_data');
    if ~exist(output_dir, 'dir'), mkdir(output_dir); end

    diary(fullfile(output_dir, 'verify_log.txt'));
    diary on;

    total_t = tic;
    for k = 1:numel(splits)
        split    = splits{k};
        out_file = fullfile(output_dir, [split '.mat']);

        fprintf('\n======================================\n');
        fprintf('Generating %s\n', split);
        fprintf('======================================\n');

        generate_dataset(split, n_samples.(split), perturbations.(split), out_file);
        verify_dataset(out_file);
    end

    fprintf('\n\n========================================\n');
    fprintf('%s All 5 datasets generated and verified.\n', char(9989));
    fprintf('Output in: %s\n', output_dir);
    fprintf('Total time: %.1f s\n', toc(total_t));
    fprintf('========================================\n');

    diary off;
end
