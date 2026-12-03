function groups = gfrp_shap_groups()
%GFRP_SHAP_GROUPS Five primitive, physically coherent explanation groups.
%   groups = gfrp_shap_groups() returns the prespecified grouping used by
%   the exact grouped interventional SHAP analysis. Derived ratios are not
%   independent players: e_over_d and w_over_d are recomputed after every
%   intervention by GFRP_GROUPED_SHAP.

groups(1) = struct('key','BaseLaminate','label','Base laminate', ...
    'variables',{{'pgfrp_grade','t_gfrp_mm','t_gfm_mm','t_ud_mm'}});
groups(2) = struct('key','GFSReinforcement','label','GFS reinforcement', ...
    'variables',{{'gfs_stack_code','gfs_layer_count','t_gfs_mm'}});
groups(3) = struct('key','BoltDiameter','label','Bolt diameter', ...
    'variables',{{'d_mm'}});
groups(4) = struct('key','EndDistance','label','End distance', ...
    'variables',{{'e_mm'}});
groups(5) = struct('key','Width','label','Width', ...
    'variables',{{'w_mm'}});
end
