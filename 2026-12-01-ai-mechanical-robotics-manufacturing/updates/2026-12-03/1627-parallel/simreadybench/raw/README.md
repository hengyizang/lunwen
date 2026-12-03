---
language:
- en
license: mit
license_link: https://huggingface.co/datasets/hcltech-robotics/simreadybench/blob/main/NVIDIA-ASSET-LICENSE.txt
pretty_name: SimReadyBench
thumbnail: https://huggingface.co/datasets/hcltech-robotics/simreadybench/resolve/main/media/social-card.png
authors:
- name: Chris von Csefalvay
  affiliation: HCLTech
- name: Pranav Doma
  affiliation: HCLTech
- name: Achyuthan Unni Krishnan
  affiliation: HCLTech
- name: Tamas Foldi
  affiliation: HCLTech
configs:
- config_name: tasks
  default: true
  data_files:
  - split: nv100
    path: benchmark/tasks.parquet
  features:
  - name: observation
    dtype: image
  - name: name
    dtype: string
  - name: task_id
    dtype: string
  - name: harbor_task_url
    dtype: string
  - name: instruction
    dtype: string
  - name: nominal_dimensions_m
    struct:
    - name: x
      dtype: float64
    - name: y
      dtype: float64
    - name: z
      dtype: float64
  - name: reference_isometric
    dtype: image
  - name: reference_front
    dtype: image
  - name: reference_side
    dtype: image
  - name: reference_top
    dtype: image
  - name: category
    dtype: string
  - name: asset_id
    dtype: string
  - name: reference_id
    dtype: string
  - name: harbor_task_ref
    dtype: string
  - name: harbor_dataset_ref
    dtype: string
  - name: run_command
    dtype: string
  - name: source_asset_url
    dtype: string
  - name: source_asset_tree_url
    dtype: string
  - name: provenance_url
    dtype: string
  - name: source_repository
    dtype: string
  - name: source_revision
    dtype: string
  - name: payload_revision
    dtype: string
- config_name: references
  data_files:
  - split: nv100
    path: viewer/relational-v2/references/nv100.parquet
  - split: nv25
    path: viewer/relational-v2/references/nv25.parquet
- config_name: results
  data_files:
  - split: test
    path:
    - viewer/harbor-v1/results/dc30f963-ebba-47f8-a052-535ce8a706f4.parquet
    - viewer/harbor-v1/results/35c72234-50c1-4481-9813-f73910d869c5.parquet
    - viewer/harbor-v1/results/e6465830-0d2a-4663-8811-76a32076b78e.parquet
  features:
  - name: id
    dtype: string
  - name: type
    dtype: string
  - name: reference_id
    dtype: string
  - name: reference_link_status
    dtype: string
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  - name: source_viewer_path
    dtype: string
  - name: source_dataset_revision
    dtype: string
  - name: name
    dtype: string
  - name: reference_set
    dtype: string
  - name: agent_version
    dtype: string
  - name: execution_backend
    dtype: string
  - name: harness_version
    dtype: string
  - name: evaluator_version
    dtype: string
  - name: formal_conformant
    dtype: bool
  - name: evaluation_complete
    dtype: bool
  - name: front_image
    dtype: image
  - name: side_image
    dtype: image
  - name: top_image
    dtype: image
  - name: harbor_job_id
    dtype: string
  - name: harbor_trial_id
    dtype: string
  - name: execution_result_id
    dtype: string
  - name: harbor_job_url
    dtype: string
  - name: harbor_visibility
    dtype: string
  - name: harbor_task_digest
    dtype: string
  - name: asset_payload_revision
    dtype: string
  - name: usd_url
    dtype: string
  - name: candidate_package_url
    dtype: string
  - name: trajectory_url
    dtype: string
  - name: metrics_url
    dtype: string
  - name: candidate_usd_sha256
    dtype: string
  - name: trajectory_sha256
    dtype: string
  - name: integrity_status
    dtype: string
  - name: attempt_kind
    dtype: string
  - name: is_final_attempt
    dtype: bool
  - name: included_in_leaderboard
    dtype: bool
  - name: retry_index
    dtype: int64
  - name: exception_type
    dtype: string
  - name: cached_input_tokens
    dtype: int64
  - name: reasoning_output_tokens
    dtype: int64
  - name: cost_kind
    dtype: string
  - name: provider_reported_cost_usd
    dtype: float64
  - name: native_trajectory_url
    dtype: string
  - name: native_trajectory_sha256
    dtype: string
  - name: report_url
    dtype: string
  - name: reward_url
    dtype: string
  - name: archive_sha256
    dtype: string
  - name: started_at
    dtype: string
  - name: finished_at
    dtype: string
  - name: parent_final_result_id
    dtype: string
  - name: artifact_manifest_url
    dtype: string
  - name: geometry_score_percent
    dtype: float64
  - name: geometry_status
    dtype: string
  - name: geometry_coverage
    dtype: float64
  - name: geometry_lower_bound_percent
    dtype: float64
  - name: geometry_upper_bound_percent
    dtype: float64
- config_name: all
  data_files:
  - split: test
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024-repaired/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024/scores.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-20261023/scores.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/scores.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/scores.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/scores.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/scores.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/scores.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/scores.parquet
  features:
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
- config_name: by_model
  features:
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  data_files:
  - split: claude_sonnet_5_5
    path:
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/scores.parquet
  - split: deepseek_ai_deepseek_v4_1_flash_1017_baseten
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024-repaired/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024/scores.parquet
  - split: gpt_6_1_sol
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-20261023/scores.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/scores.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/scores.parquet
  - split: nvidia_nvidia_nemotron_3_5_super_vl_120b_a12b_nvfp4_baseten
    path:
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/scores.parquet
  - split: qwen_qwen3_5_397b_a17b_deepinfra
    path:
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/scores.parquet
  - split: zai_org_glm_5_3_flash_baseten
    path:
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/scores.parquet
- config_name: by_harness
  features:
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  data_files:
  - split: codex
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024-repaired/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024/scores.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-20261023/scores.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/scores.parquet
  - split: pi
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024/scores.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/scores.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/scores.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/scores.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/scores.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/scores.parquet
- config_name: by_skills
  features:
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  data_files:
  - split: none
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024/scores.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/scores.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/scores.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/scores.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/scores.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/scores.parquet
  - split: selected
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024-repaired/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024/scores.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-20261023/scores.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/scores.parquet
- config_name: by_reference_set
  features:
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  data_files:
  - split: nv25
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024-repaired/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024/scores.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-20261023/scores.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/scores.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/scores.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/scores.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/scores.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/scores.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/scores.parquet
- config_name: by_protocol
  features:
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  data_files:
  - split: authoring_64_bounded_output_4096_v1_tools_bounded_v1_continue_length_v
    path:
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/scores.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/scores.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/scores.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/scores.parquet
  - split: authoring_64_native_output_v1
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024-repaired/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024/scores.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-20261023/scores.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/scores.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/scores.parquet
- config_name: by_reasoning
  features:
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  data_files:
  - split: high
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-20261023/scores.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/scores.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/scores.parquet
  - split: low
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024-repaired/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024/scores.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/scores.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/scores.parquet
  - split: 'off'
    path:
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/scores.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/scores.parquet
- config_name: by_asset
  features:
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  data_files:
  - split: accessory_eyeglasses_a01
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024-repaired/by_asset/accessory_eyeglasses_a01.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/by_asset/accessory_eyeglasses_a01.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024/by_asset/accessory_eyeglasses_a01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-20261023/by_asset/accessory_eyeglasses_a01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/accessory_eyeglasses_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/accessory_eyeglasses_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/accessory_eyeglasses_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/accessory_eyeglasses_a01.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/by_asset/accessory_eyeglasses_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/accessory_eyeglasses_a01.parquet
  - split: box_cardboard_open_a01
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024-repaired/by_asset/box_cardboard_open_a01.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/by_asset/box_cardboard_open_a01.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024/by_asset/box_cardboard_open_a01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-20261023/by_asset/box_cardboard_open_a01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/box_cardboard_open_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/box_cardboard_open_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/box_cardboard_open_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/box_cardboard_open_a01.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/by_asset/box_cardboard_open_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/box_cardboard_open_a01.parquet
  - split: bucket_utility_red_a01
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/by_asset/bucket_utility_red_a01.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024/by_asset/bucket_utility_red_a01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-20261023/by_asset/bucket_utility_red_a01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/bucket_utility_red_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/bucket_utility_red_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/bucket_utility_red_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/bucket_utility_red_a01.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/by_asset/bucket_utility_red_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/bucket_utility_red_a01.parquet
  - split: chair_office_amf_black_a01
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024/scores.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/by_asset/chair_office_amf_black_a01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-20261023/by_asset/chair_office_amf_black_a01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/chair_office_amf_black_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/chair_office_amf_black_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/chair_office_amf_black_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/chair_office_amf_black_a01.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/by_asset/chair_office_amf_black_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/chair_office_amf_black_a01.parquet
  - split: cleaning_cloth_a01
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/by_asset/cleaning_cloth_a01.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024/by_asset/cleaning_cloth_a01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-20261023/by_asset/cleaning_cloth_a01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/cleaning_cloth_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/cleaning_cloth_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/cleaning_cloth_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/cleaning_cloth_a01.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/by_asset/cleaning_cloth_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/cleaning_cloth_a01.parquet
  - split: container_bottle_glass_a01
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/by_asset/container_bottle_glass_a01.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024/by_asset/container_bottle_glass_a01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/container_bottle_glass_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/container_bottle_glass_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/container_bottle_glass_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/container_bottle_glass_a01.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/by_asset/container_bottle_glass_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/container_bottle_glass_a01.parquet
  - split: enginecomponent_camshaft_a01
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/by_asset/enginecomponent_camshaft_a01.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024/by_asset/enginecomponent_camshaft_a01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/enginecomponent_camshaft_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/enginecomponent_camshaft_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/enginecomponent_camshaft_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/enginecomponent_camshaft_a01.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/by_asset/enginecomponent_camshaft_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/enginecomponent_camshaft_a01.parquet
  - split: food_beverage_coffeecup_a01
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/by_asset/food_beverage_coffeecup_a01.parquet
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024/by_asset/food_beverage_coffeecup_a01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/food_beverage_coffeecup_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/food_beverage_coffeecup_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/food_beverage_coffeecup_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/food_beverage_coffeecup_a01.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/by_asset/food_beverage_coffeecup_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/food_beverage_coffeecup_a01.parquet
  - split: food_prepared_croissant_a01
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/by_asset/food_prepared_croissant_a01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/food_prepared_croissant_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/food_prepared_croissant_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/food_prepared_croissant_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/food_prepared_croissant_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/food_prepared_croissant_a01.parquet
  - split: food_produce_banana_a01
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/by_asset/food_produce_banana_a01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/food_produce_banana_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/food_produce_banana_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/food_produce_banana_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/food_produce_banana_a01.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/by_asset/food_produce_banana_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/food_produce_banana_a01.parquet
  - split: food_produce_broccoli_b01
    path:
    - viewer/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired/by_asset/food_produce_broccoli_b01.parquet
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/food_produce_broccoli_b01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/food_produce_broccoli_b01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/food_produce_broccoli_b01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/food_produce_broccoli_b01.parquet
    - viewer/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022/by_asset/food_produce_broccoli_b01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/food_produce_broccoli_b01.parquet
  - split: handtool_hammer_crosspeen_a01
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/handtool_hammer_crosspeen_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/handtool_hammer_crosspeen_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/handtool_hammer_crosspeen_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/handtool_hammer_crosspeen_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/handtool_hammer_crosspeen_a01.parquet
  - split: handtool_wrench_adjustable_a01
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/handtool_wrench_adjustable_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/handtool_wrench_adjustable_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/handtool_wrench_adjustable_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/handtool_wrench_adjustable_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/handtool_wrench_adjustable_a01.parquet
  - split: handtruck_convertible_steel_red_a01
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/handtruck_convertible_steel_red_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/handtruck_convertible_steel_red_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/handtruck_convertible_steel_red_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/handtruck_convertible_steel_red_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/handtruck_convertible_steel_red_a01.parquet
  - split: kitchenware_kettle_a01
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/kitchenware_kettle_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/kitchenware_kettle_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/kitchenware_kettle_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/kitchenware_kettle_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/kitchenware_kettle_a01.parquet
  - split: kitchenware_pan_j01
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/kitchenware_pan_j01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/kitchenware_pan_j01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/kitchenware_pan_j01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/kitchenware_pan_j01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/kitchenware_pan_j01.parquet
  - split: pallet_wood_recycled_a05
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/pallet_wood_recycled_a05.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/pallet_wood_recycled_a05.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/pallet_wood_recycled_a05.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/pallet_wood_recycled_a05.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/pallet_wood_recycled_a05.parquet
  - split: powertool_drill_b01
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/powertool_drill_b01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/powertool_drill_b01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/powertool_drill_b01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/powertool_drill_b01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/powertool_drill_b01.parquet
  - split: ppe_helmet_hardhat_a01
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/ppe_helmet_hardhat_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/ppe_helmet_hardhat_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/ppe_helmet_hardhat_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/ppe_helmet_hardhat_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/ppe_helmet_hardhat_a01.parquet
  - split: servicetool_funnel_flexiblespout_a01
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/servicetool_funnel_flexiblespout_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/servicetool_funnel_flexiblespout_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/servicetool_funnel_flexiblespout_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/servicetool_funnel_flexiblespout_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/servicetool_funnel_flexiblespout_a01.parquet
  - split: sign_wetfloor_a01
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/sign_wetfloor_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/sign_wetfloor_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/sign_wetfloor_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/sign_wetfloor_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/sign_wetfloor_a01.parquet
  - split: suspension_coilover_rear_b01
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/suspension_coilover_rear_b01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/suspension_coilover_rear_b01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/suspension_coilover_rear_b01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/suspension_coilover_rear_b01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/suspension_coilover_rear_b01.parquet
  - split: tools_fireextinguisher_co2_a01
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/tools_fireextinguisher_co2_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/tools_fireextinguisher_co2_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/tools_fireextinguisher_co2_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/tools_fireextinguisher_co2_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/tools_fireextinguisher_co2_a01.parquet
  - split: utensils_scissors_a01
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/utensils_scissors_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/utensils_scissors_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/utensils_scissors_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/utensils_scissors_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/utensils_scissors_a01.parquet
  - split: wheelassembly_wheel_rim_a01
    path:
    - viewer/gpt61-sol-high-codex-orichalcum-full-20261023/by_asset/wheelassembly_wheel_rim_a01.parquet
    - viewer/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021/by_asset/wheelassembly_wheel_rim_a01.parquet
    - viewer/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020/by_asset/wheelassembly_wheel_rim_a01.parquet
    - viewer/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022/by_asset/wheelassembly_wheel_rim_a01.parquet
    - viewer/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7/by_asset/wheelassembly_wheel_rim_a01.parquet
- config_name: legacy_results
  data_files:
  - split: test
    path:
    - viewer/relational-v1/results/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024-repaired.parquet
    - viewer/relational-v1/results/deepseek-v41-flash-1017-baseten-low-codex-orichalcum-20261024.parquet
    - viewer/relational-v1/results/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024-repaired.parquet
    - viewer/relational-v1/results/deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024.parquet
    - viewer/relational-v1/results/gpt61-sol-high-codex-orichalcum-20261023.parquet
    - viewer/relational-v1/results/gpt61-sol-high-codex-orichalcum-full-20261023.parquet
    - viewer/relational-v1/results/nv25-glm53-flash-low-turn64-output4096-bounded-v1-continue-length-v1-local-20261021.parquet
    - viewer/relational-v1/results/nv25-gpt-6.1-sol-high-pi-none-turn64-20261020.parquet
    - viewer/relational-v1/results/nv25-nemotron35-vl-nvfp4-off-pi-turn64-output4096-local-20261022.parquet
    - viewer/relational-v1/results/nv25-qwen35-397b-off-pi-turn64-output4096-local-20261022.parquet
    - viewer/relational-v1/results/nv25-sonnet55-low-pi-none-turn64-output4096-local-20261022-capture-complete-poles-v7.parquet
  features:
  - name: id
    dtype: string
  - name: type
    dtype: string
  - name: reference_id
    dtype: string
  - name: reference_link_status
    dtype: string
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  - name: source_viewer_path
    dtype: string
  - name: source_dataset_revision
    dtype: string
  - name: name
    dtype: string
  - name: reference_set
    dtype: string
  - name: agent_version
    dtype: string
  - name: execution_backend
    dtype: string
  - name: harness_version
    dtype: string
  - name: evaluator_version
    dtype: string
  - name: formal_conformant
    dtype: bool
  - name: evaluation_complete
    dtype: bool
  - name: front_image
    dtype: image
  - name: side_image
    dtype: image
  - name: top_image
    dtype: image
  - name: harbor_job_id
    dtype: string
  - name: harbor_trial_id
    dtype: string
  - name: execution_result_id
    dtype: string
  - name: harbor_job_url
    dtype: string
  - name: harbor_visibility
    dtype: string
  - name: harbor_task_digest
    dtype: string
  - name: asset_payload_revision
    dtype: string
  - name: usd_url
    dtype: string
  - name: candidate_package_url
    dtype: string
  - name: trajectory_url
    dtype: string
  - name: metrics_url
    dtype: string
  - name: candidate_usd_sha256
    dtype: string
  - name: trajectory_sha256
    dtype: string
  - name: integrity_status
    dtype: string
  - name: attempt_kind
    dtype: string
  - name: is_final_attempt
    dtype: bool
  - name: included_in_leaderboard
    dtype: bool
  - name: retry_index
    dtype: int64
  - name: exception_type
    dtype: string
  - name: cached_input_tokens
    dtype: int64
  - name: reasoning_output_tokens
    dtype: int64
  - name: cost_kind
    dtype: string
  - name: provider_reported_cost_usd
    dtype: float64
  - name: native_trajectory_url
    dtype: string
  - name: native_trajectory_sha256
    dtype: string
  - name: report_url
    dtype: string
  - name: reward_url
    dtype: string
  - name: archive_sha256
    dtype: string
  - name: started_at
    dtype: string
  - name: finished_at
    dtype: string
  - name: parent_final_result_id
    dtype: string
  - name: artifact_manifest_url
    dtype: string
  - name: geometry_score_percent
    dtype: float64
  - name: geometry_status
    dtype: string
  - name: geometry_coverage
    dtype: float64
  - name: geometry_lower_bound_percent
    dtype: float64
  - name: geometry_upper_bound_percent
    dtype: float64
- config_name: examples
  data_files:
  - split: test
    path: viewer/harbor-v1/results/816d368d-44ed-4f5c-b574-397ea6065983-af5fd2da-f25c-4615-9d21-f1d2b436323e.parquet
  features:
  - name: id
    dtype: string
  - name: type
    dtype: string
  - name: reference_id
    dtype: string
  - name: reference_link_status
    dtype: string
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  - name: source_viewer_path
    dtype: string
  - name: source_dataset_revision
    dtype: string
  - name: name
    dtype: string
  - name: reference_set
    dtype: string
  - name: agent_version
    dtype: string
  - name: execution_backend
    dtype: string
  - name: harness_version
    dtype: string
  - name: evaluator_version
    dtype: string
  - name: formal_conformant
    dtype: bool
  - name: evaluation_complete
    dtype: bool
  - name: front_image
    dtype: image
  - name: side_image
    dtype: image
  - name: top_image
    dtype: image
  - name: harbor_job_id
    dtype: string
  - name: harbor_trial_id
    dtype: string
  - name: execution_result_id
    dtype: string
  - name: harbor_job_url
    dtype: string
  - name: harbor_visibility
    dtype: string
  - name: harbor_task_digest
    dtype: string
  - name: asset_payload_revision
    dtype: string
  - name: usd_url
    dtype: string
  - name: candidate_package_url
    dtype: string
  - name: trajectory_url
    dtype: string
  - name: metrics_url
    dtype: string
  - name: candidate_usd_sha256
    dtype: string
  - name: trajectory_sha256
    dtype: string
  - name: integrity_status
    dtype: string
  - name: attempt_kind
    dtype: string
  - name: is_final_attempt
    dtype: bool
  - name: included_in_leaderboard
    dtype: bool
  - name: retry_index
    dtype: int64
  - name: exception_type
    dtype: string
  - name: cached_input_tokens
    dtype: int64
  - name: reasoning_output_tokens
    dtype: int64
  - name: cost_kind
    dtype: string
  - name: provider_reported_cost_usd
    dtype: float64
  - name: native_trajectory_url
    dtype: string
  - name: native_trajectory_sha256
    dtype: string
  - name: report_url
    dtype: string
  - name: reward_url
    dtype: string
  - name: archive_sha256
    dtype: string
  - name: started_at
    dtype: string
  - name: finished_at
    dtype: string
  - name: parent_final_result_id
    dtype: string
  - name: artifact_manifest_url
    dtype: string
  - name: geometry_score_percent
    dtype: float64
  - name: geometry_status
    dtype: string
  - name: geometry_coverage
    dtype: float64
  - name: geometry_lower_bound_percent
    dtype: float64
  - name: geometry_upper_bound_percent
    dtype: float64
- config_name: result_attempts
  data_files:
  - split: test
    path:
    - viewer/harbor-v1/attempts/dc30f963-ebba-47f8-a052-535ce8a706f4.parquet
    - viewer/harbor-v1/attempts/35c72234-50c1-4481-9813-f73910d869c5.parquet
    - viewer/harbor-v1/attempts/e6465830-0d2a-4663-8811-76a32076b78e.parquet
  features:
  - name: id
    dtype: string
  - name: type
    dtype: string
  - name: reference_id
    dtype: string
  - name: reference_link_status
    dtype: string
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  - name: source_viewer_path
    dtype: string
  - name: source_dataset_revision
    dtype: string
  - name: name
    dtype: string
  - name: reference_set
    dtype: string
  - name: agent_version
    dtype: string
  - name: execution_backend
    dtype: string
  - name: harness_version
    dtype: string
  - name: evaluator_version
    dtype: string
  - name: formal_conformant
    dtype: bool
  - name: evaluation_complete
    dtype: bool
  - name: front_image
    dtype: image
  - name: side_image
    dtype: image
  - name: top_image
    dtype: image
  - name: harbor_job_id
    dtype: string
  - name: harbor_trial_id
    dtype: string
  - name: execution_result_id
    dtype: string
  - name: harbor_job_url
    dtype: string
  - name: harbor_visibility
    dtype: string
  - name: harbor_task_digest
    dtype: string
  - name: asset_payload_revision
    dtype: string
  - name: usd_url
    dtype: string
  - name: candidate_package_url
    dtype: string
  - name: trajectory_url
    dtype: string
  - name: metrics_url
    dtype: string
  - name: candidate_usd_sha256
    dtype: string
  - name: trajectory_sha256
    dtype: string
  - name: integrity_status
    dtype: string
  - name: attempt_kind
    dtype: string
  - name: is_final_attempt
    dtype: bool
  - name: included_in_leaderboard
    dtype: bool
  - name: retry_index
    dtype: int64
  - name: exception_type
    dtype: string
  - name: cached_input_tokens
    dtype: int64
  - name: reasoning_output_tokens
    dtype: int64
  - name: cost_kind
    dtype: string
  - name: provider_reported_cost_usd
    dtype: float64
  - name: native_trajectory_url
    dtype: string
  - name: native_trajectory_sha256
    dtype: string
  - name: report_url
    dtype: string
  - name: reward_url
    dtype: string
  - name: archive_sha256
    dtype: string
  - name: started_at
    dtype: string
  - name: finished_at
    dtype: string
  - name: parent_final_result_id
    dtype: string
  - name: artifact_manifest_url
    dtype: string
  - name: geometry_score_percent
    dtype: float64
  - name: geometry_status
    dtype: string
  - name: geometry_coverage
    dtype: float64
  - name: geometry_lower_bound_percent
    dtype: float64
  - name: geometry_upper_bound_percent
    dtype: float64
- config_name: nemotron_results
  data_files:
  - split: test
    path: viewer/harbor-v1/results/ed242be1-ed4f-4caa-815d-9ce76615afe4.parquet
  features:
  - name: id
    dtype: string
  - name: type
    dtype: string
  - name: reference_id
    dtype: string
  - name: reference_link_status
    dtype: string
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  - name: source_viewer_path
    dtype: string
  - name: source_dataset_revision
    dtype: string
  - name: name
    dtype: string
  - name: reference_set
    dtype: string
  - name: agent_version
    dtype: string
  - name: execution_backend
    dtype: string
  - name: harness_version
    dtype: string
  - name: evaluator_version
    dtype: string
  - name: formal_conformant
    dtype: bool
  - name: evaluation_complete
    dtype: bool
  - name: front_image
    dtype: image
  - name: side_image
    dtype: image
  - name: top_image
    dtype: image
  - name: harbor_job_id
    dtype: string
  - name: harbor_trial_id
    dtype: string
  - name: execution_result_id
    dtype: string
  - name: harbor_job_url
    dtype: string
  - name: harbor_visibility
    dtype: string
  - name: harbor_task_digest
    dtype: string
  - name: asset_payload_revision
    dtype: string
  - name: usd_url
    dtype: string
  - name: candidate_package_url
    dtype: string
  - name: trajectory_url
    dtype: string
  - name: metrics_url
    dtype: string
  - name: candidate_usd_sha256
    dtype: string
  - name: trajectory_sha256
    dtype: string
  - name: integrity_status
    dtype: string
  - name: attempt_kind
    dtype: string
  - name: is_final_attempt
    dtype: bool
  - name: included_in_leaderboard
    dtype: bool
  - name: retry_index
    dtype: int64
  - name: exception_type
    dtype: string
  - name: cached_input_tokens
    dtype: int64
  - name: reasoning_output_tokens
    dtype: int64
  - name: cost_kind
    dtype: string
  - name: provider_reported_cost_usd
    dtype: float64
  - name: native_trajectory_url
    dtype: string
  - name: native_trajectory_sha256
    dtype: string
  - name: report_url
    dtype: string
  - name: reward_url
    dtype: string
  - name: archive_sha256
    dtype: string
  - name: started_at
    dtype: string
  - name: finished_at
    dtype: string
  - name: parent_final_result_id
    dtype: string
  - name: artifact_manifest_url
    dtype: string
  - name: geometry_score_percent
    dtype: float64
  - name: geometry_status
    dtype: string
  - name: geometry_coverage
    dtype: float64
  - name: geometry_lower_bound_percent
    dtype: float64
  - name: geometry_upper_bound_percent
    dtype: float64
- config_name: nemotron_attempts
  data_files:
  - split: test
    path: viewer/harbor-v1/attempts/ed242be1-ed4f-4caa-815d-9ce76615afe4.parquet
  features:
  - name: id
    dtype: string
  - name: type
    dtype: string
  - name: reference_id
    dtype: string
  - name: reference_link_status
    dtype: string
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  - name: source_viewer_path
    dtype: string
  - name: source_dataset_revision
    dtype: string
  - name: name
    dtype: string
  - name: reference_set
    dtype: string
  - name: agent_version
    dtype: string
  - name: execution_backend
    dtype: string
  - name: harness_version
    dtype: string
  - name: evaluator_version
    dtype: string
  - name: formal_conformant
    dtype: bool
  - name: evaluation_complete
    dtype: bool
  - name: front_image
    dtype: image
  - name: side_image
    dtype: image
  - name: top_image
    dtype: image
  - name: harbor_job_id
    dtype: string
  - name: harbor_trial_id
    dtype: string
  - name: execution_result_id
    dtype: string
  - name: harbor_job_url
    dtype: string
  - name: harbor_visibility
    dtype: string
  - name: harbor_task_digest
    dtype: string
  - name: asset_payload_revision
    dtype: string
  - name: usd_url
    dtype: string
  - name: candidate_package_url
    dtype: string
  - name: trajectory_url
    dtype: string
  - name: metrics_url
    dtype: string
  - name: candidate_usd_sha256
    dtype: string
  - name: trajectory_sha256
    dtype: string
  - name: integrity_status
    dtype: string
  - name: attempt_kind
    dtype: string
  - name: is_final_attempt
    dtype: bool
  - name: included_in_leaderboard
    dtype: bool
  - name: retry_index
    dtype: int64
  - name: exception_type
    dtype: string
  - name: cached_input_tokens
    dtype: int64
  - name: reasoning_output_tokens
    dtype: int64
  - name: cost_kind
    dtype: string
  - name: provider_reported_cost_usd
    dtype: float64
  - name: native_trajectory_url
    dtype: string
  - name: native_trajectory_sha256
    dtype: string
  - name: report_url
    dtype: string
  - name: reward_url
    dtype: string
  - name: archive_sha256
    dtype: string
  - name: started_at
    dtype: string
  - name: finished_at
    dtype: string
  - name: parent_final_result_id
    dtype: string
  - name: artifact_manifest_url
    dtype: string
  - name: geometry_score_percent
    dtype: float64
  - name: geometry_status
    dtype: string
  - name: geometry_coverage
    dtype: float64
  - name: geometry_lower_bound_percent
    dtype: float64
  - name: geometry_upper_bound_percent
    dtype: float64
- config_name: deepseek_results
  data_files:
  - split: test
    path: viewer/harbor-v1/results/0f2b2409-7945-44b8-abb4-c4faef268035.parquet
  features:
  - name: id
    dtype: string
  - name: type
    dtype: string
  - name: reference_id
    dtype: string
  - name: reference_link_status
    dtype: string
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  - name: source_viewer_path
    dtype: string
  - name: source_dataset_revision
    dtype: string
  - name: name
    dtype: string
  - name: reference_set
    dtype: string
  - name: agent_version
    dtype: string
  - name: execution_backend
    dtype: string
  - name: harness_version
    dtype: string
  - name: evaluator_version
    dtype: string
  - name: formal_conformant
    dtype: bool
  - name: evaluation_complete
    dtype: bool
  - name: front_image
    dtype: image
  - name: side_image
    dtype: image
  - name: top_image
    dtype: image
  - name: harbor_job_id
    dtype: string
  - name: harbor_trial_id
    dtype: string
  - name: execution_result_id
    dtype: string
  - name: harbor_job_url
    dtype: string
  - name: harbor_visibility
    dtype: string
  - name: harbor_task_digest
    dtype: string
  - name: asset_payload_revision
    dtype: string
  - name: usd_url
    dtype: string
  - name: candidate_package_url
    dtype: string
  - name: trajectory_url
    dtype: string
  - name: metrics_url
    dtype: string
  - name: candidate_usd_sha256
    dtype: string
  - name: trajectory_sha256
    dtype: string
  - name: integrity_status
    dtype: string
  - name: attempt_kind
    dtype: string
  - name: is_final_attempt
    dtype: bool
  - name: included_in_leaderboard
    dtype: bool
  - name: retry_index
    dtype: int64
  - name: exception_type
    dtype: string
  - name: cached_input_tokens
    dtype: int64
  - name: reasoning_output_tokens
    dtype: int64
  - name: cost_kind
    dtype: string
  - name: provider_reported_cost_usd
    dtype: float64
  - name: native_trajectory_url
    dtype: string
  - name: native_trajectory_sha256
    dtype: string
  - name: report_url
    dtype: string
  - name: reward_url
    dtype: string
  - name: archive_sha256
    dtype: string
  - name: started_at
    dtype: string
  - name: finished_at
    dtype: string
  - name: parent_final_result_id
    dtype: string
  - name: artifact_manifest_url
    dtype: string
  - name: geometry_score_percent
    dtype: float64
  - name: geometry_status
    dtype: string
  - name: geometry_coverage
    dtype: float64
  - name: geometry_lower_bound_percent
    dtype: float64
  - name: geometry_upper_bound_percent
    dtype: float64
  - name: harness
    dtype: string
  - name: authoring_label
    dtype: string
  - name: candidate_invalid
    dtype: bool
  - name: recording_url
    dtype: string
- config_name: deepseek_attempts
  data_files:
  - split: test
    path: viewer/harbor-v1/attempts/0f2b2409-7945-44b8-abb4-c4faef268035.parquet
  features:
  - name: id
    dtype: string
  - name: type
    dtype: string
  - name: reference_id
    dtype: string
  - name: reference_link_status
    dtype: string
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  - name: source_viewer_path
    dtype: string
  - name: source_dataset_revision
    dtype: string
  - name: name
    dtype: string
  - name: reference_set
    dtype: string
  - name: agent_version
    dtype: string
  - name: execution_backend
    dtype: string
  - name: harness_version
    dtype: string
  - name: evaluator_version
    dtype: string
  - name: formal_conformant
    dtype: bool
  - name: evaluation_complete
    dtype: bool
  - name: front_image
    dtype: image
  - name: side_image
    dtype: image
  - name: top_image
    dtype: image
  - name: harbor_job_id
    dtype: string
  - name: harbor_trial_id
    dtype: string
  - name: execution_result_id
    dtype: string
  - name: harbor_job_url
    dtype: string
  - name: harbor_visibility
    dtype: string
  - name: harbor_task_digest
    dtype: string
  - name: asset_payload_revision
    dtype: string
  - name: usd_url
    dtype: string
  - name: candidate_package_url
    dtype: string
  - name: trajectory_url
    dtype: string
  - name: metrics_url
    dtype: string
  - name: candidate_usd_sha256
    dtype: string
  - name: trajectory_sha256
    dtype: string
  - name: integrity_status
    dtype: string
  - name: attempt_kind
    dtype: string
  - name: is_final_attempt
    dtype: bool
  - name: included_in_leaderboard
    dtype: bool
  - name: retry_index
    dtype: int64
  - name: exception_type
    dtype: string
  - name: cached_input_tokens
    dtype: int64
  - name: reasoning_output_tokens
    dtype: int64
  - name: cost_kind
    dtype: string
  - name: provider_reported_cost_usd
    dtype: float64
  - name: native_trajectory_url
    dtype: string
  - name: native_trajectory_sha256
    dtype: string
  - name: report_url
    dtype: string
  - name: reward_url
    dtype: string
  - name: archive_sha256
    dtype: string
  - name: started_at
    dtype: string
  - name: finished_at
    dtype: string
  - name: parent_final_result_id
    dtype: string
  - name: artifact_manifest_url
    dtype: string
  - name: geometry_score_percent
    dtype: float64
  - name: geometry_status
    dtype: string
  - name: geometry_coverage
    dtype: float64
  - name: geometry_lower_bound_percent
    dtype: float64
  - name: geometry_upper_bound_percent
    dtype: float64
  - name: harness
    dtype: string
  - name: authoring_label
    dtype: string
  - name: candidate_invalid
    dtype: bool
  - name: recording_url
    dtype: string
- config_name: claude_results
  data_files:
  - split: test
    path: viewer/harbor-v1/results/e03b16cc-bf75-4247-9b96-467a3685c942.parquet
  features:
  - name: id
    dtype: string
  - name: type
    dtype: string
  - name: reference_id
    dtype: string
  - name: reference_link_status
    dtype: string
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  - name: source_viewer_path
    dtype: string
  - name: source_dataset_revision
    dtype: string
  - name: name
    dtype: string
  - name: reference_set
    dtype: string
  - name: agent_version
    dtype: string
  - name: execution_backend
    dtype: string
  - name: harness_version
    dtype: string
  - name: evaluator_version
    dtype: string
  - name: formal_conformant
    dtype: bool
  - name: evaluation_complete
    dtype: bool
  - name: front_image
    dtype: image
  - name: side_image
    dtype: image
  - name: top_image
    dtype: image
  - name: harbor_job_id
    dtype: string
  - name: harbor_trial_id
    dtype: string
  - name: execution_result_id
    dtype: string
  - name: harbor_job_url
    dtype: string
  - name: harbor_visibility
    dtype: string
  - name: harbor_task_digest
    dtype: string
  - name: asset_payload_revision
    dtype: string
  - name: usd_url
    dtype: string
  - name: candidate_package_url
    dtype: string
  - name: trajectory_url
    dtype: string
  - name: metrics_url
    dtype: string
  - name: candidate_usd_sha256
    dtype: string
  - name: trajectory_sha256
    dtype: string
  - name: integrity_status
    dtype: string
  - name: attempt_kind
    dtype: string
  - name: is_final_attempt
    dtype: bool
  - name: included_in_leaderboard
    dtype: bool
  - name: retry_index
    dtype: int64
  - name: exception_type
    dtype: string
  - name: cached_input_tokens
    dtype: int64
  - name: reasoning_output_tokens
    dtype: int64
  - name: cost_kind
    dtype: string
  - name: provider_reported_cost_usd
    dtype: float64
  - name: native_trajectory_url
    dtype: string
  - name: native_trajectory_sha256
    dtype: string
  - name: report_url
    dtype: string
  - name: reward_url
    dtype: string
  - name: archive_sha256
    dtype: string
  - name: started_at
    dtype: string
  - name: finished_at
    dtype: string
  - name: parent_final_result_id
    dtype: string
  - name: artifact_manifest_url
    dtype: string
  - name: geometry_score_percent
    dtype: float64
  - name: geometry_status
    dtype: string
  - name: geometry_coverage
    dtype: float64
  - name: geometry_lower_bound_percent
    dtype: float64
  - name: geometry_upper_bound_percent
    dtype: float64
  - name: harness
    dtype: string
  - name: authoring_label
    dtype: string
  - name: candidate_invalid
    dtype: bool
  - name: recording_url
    dtype: string
- config_name: claude_attempts
  data_files:
  - split: test
    path: viewer/harbor-v1/attempts/e03b16cc-bf75-4247-9b96-467a3685c942.parquet
  features:
  - name: id
    dtype: string
  - name: type
    dtype: string
  - name: reference_id
    dtype: string
  - name: reference_link_status
    dtype: string
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  - name: source_viewer_path
    dtype: string
  - name: source_dataset_revision
    dtype: string
  - name: name
    dtype: string
  - name: reference_set
    dtype: string
  - name: agent_version
    dtype: string
  - name: execution_backend
    dtype: string
  - name: harness_version
    dtype: string
  - name: evaluator_version
    dtype: string
  - name: formal_conformant
    dtype: bool
  - name: evaluation_complete
    dtype: bool
  - name: front_image
    dtype: image
  - name: side_image
    dtype: image
  - name: top_image
    dtype: image
  - name: harbor_job_id
    dtype: string
  - name: harbor_trial_id
    dtype: string
  - name: execution_result_id
    dtype: string
  - name: harbor_job_url
    dtype: string
  - name: harbor_visibility
    dtype: string
  - name: harbor_task_digest
    dtype: string
  - name: asset_payload_revision
    dtype: string
  - name: usd_url
    dtype: string
  - name: candidate_package_url
    dtype: string
  - name: trajectory_url
    dtype: string
  - name: metrics_url
    dtype: string
  - name: candidate_usd_sha256
    dtype: string
  - name: trajectory_sha256
    dtype: string
  - name: integrity_status
    dtype: string
  - name: attempt_kind
    dtype: string
  - name: is_final_attempt
    dtype: bool
  - name: included_in_leaderboard
    dtype: bool
  - name: retry_index
    dtype: int64
  - name: exception_type
    dtype: string
  - name: cached_input_tokens
    dtype: int64
  - name: reasoning_output_tokens
    dtype: int64
  - name: cost_kind
    dtype: string
  - name: provider_reported_cost_usd
    dtype: float64
  - name: native_trajectory_url
    dtype: string
  - name: native_trajectory_sha256
    dtype: string
  - name: report_url
    dtype: string
  - name: reward_url
    dtype: string
  - name: archive_sha256
    dtype: string
  - name: started_at
    dtype: string
  - name: finished_at
    dtype: string
  - name: parent_final_result_id
    dtype: string
  - name: artifact_manifest_url
    dtype: string
  - name: geometry_score_percent
    dtype: float64
  - name: geometry_status
    dtype: string
  - name: geometry_coverage
    dtype: float64
  - name: geometry_lower_bound_percent
    dtype: float64
  - name: geometry_upper_bound_percent
    dtype: float64
  - name: harness
    dtype: string
  - name: authoring_label
    dtype: string
  - name: candidate_invalid
    dtype: bool
  - name: recording_url
    dtype: string
- config_name: deepseek_cad_results
  data_files:
  - split: test
    path: viewer/harbor-v1/results/f5f94694-fb90-4593-9d21-8c5b1cb75e42.parquet
  features:
  - name: id
    dtype: string
  - name: type
    dtype: string
  - name: reference_id
    dtype: string
  - name: reference_link_status
    dtype: string
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  - name: source_viewer_path
    dtype: string
  - name: source_dataset_revision
    dtype: string
  - name: name
    dtype: string
  - name: reference_set
    dtype: string
  - name: agent_version
    dtype: string
  - name: execution_backend
    dtype: string
  - name: harness_version
    dtype: string
  - name: evaluator_version
    dtype: string
  - name: formal_conformant
    dtype: bool
  - name: evaluation_complete
    dtype: bool
  - name: front_image
    dtype: image
  - name: side_image
    dtype: image
  - name: top_image
    dtype: image
  - name: harbor_job_id
    dtype: string
  - name: harbor_trial_id
    dtype: string
  - name: execution_result_id
    dtype: string
  - name: harbor_job_url
    dtype: string
  - name: harbor_visibility
    dtype: string
  - name: harbor_task_digest
    dtype: string
  - name: asset_payload_revision
    dtype: string
  - name: usd_url
    dtype: string
  - name: candidate_package_url
    dtype: string
  - name: trajectory_url
    dtype: string
  - name: metrics_url
    dtype: string
  - name: candidate_usd_sha256
    dtype: string
  - name: trajectory_sha256
    dtype: string
  - name: integrity_status
    dtype: string
  - name: attempt_kind
    dtype: string
  - name: is_final_attempt
    dtype: bool
  - name: included_in_leaderboard
    dtype: bool
  - name: retry_index
    dtype: int64
  - name: exception_type
    dtype: string
  - name: cached_input_tokens
    dtype: int64
  - name: reasoning_output_tokens
    dtype: int64
  - name: cost_kind
    dtype: string
  - name: provider_reported_cost_usd
    dtype: float64
  - name: native_trajectory_url
    dtype: string
  - name: native_trajectory_sha256
    dtype: string
  - name: report_url
    dtype: string
  - name: reward_url
    dtype: string
  - name: archive_sha256
    dtype: string
  - name: started_at
    dtype: string
  - name: finished_at
    dtype: string
  - name: parent_final_result_id
    dtype: string
  - name: artifact_manifest_url
    dtype: string
  - name: geometry_score_percent
    dtype: float64
  - name: geometry_status
    dtype: string
  - name: geometry_coverage
    dtype: float64
  - name: geometry_lower_bound_percent
    dtype: float64
  - name: geometry_upper_bound_percent
    dtype: float64
  - name: harness
    dtype: string
  - name: authoring_label
    dtype: string
  - name: candidate_invalid
    dtype: bool
  - name: recording_url
    dtype: string
- config_name: deepseek_cad_attempts
  data_files:
  - split: test
    path: viewer/harbor-v1/attempts/f5f94694-fb90-4593-9d21-8c5b1cb75e42.parquet
  features:
  - name: id
    dtype: string
  - name: type
    dtype: string
  - name: reference_id
    dtype: string
  - name: reference_link_status
    dtype: string
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  - name: source_viewer_path
    dtype: string
  - name: source_dataset_revision
    dtype: string
  - name: name
    dtype: string
  - name: reference_set
    dtype: string
  - name: agent_version
    dtype: string
  - name: execution_backend
    dtype: string
  - name: harness_version
    dtype: string
  - name: evaluator_version
    dtype: string
  - name: formal_conformant
    dtype: bool
  - name: evaluation_complete
    dtype: bool
  - name: front_image
    dtype: image
  - name: side_image
    dtype: image
  - name: top_image
    dtype: image
  - name: harbor_job_id
    dtype: string
  - name: harbor_trial_id
    dtype: string
  - name: execution_result_id
    dtype: string
  - name: harbor_job_url
    dtype: string
  - name: harbor_visibility
    dtype: string
  - name: harbor_task_digest
    dtype: string
  - name: asset_payload_revision
    dtype: string
  - name: usd_url
    dtype: string
  - name: candidate_package_url
    dtype: string
  - name: trajectory_url
    dtype: string
  - name: metrics_url
    dtype: string
  - name: candidate_usd_sha256
    dtype: string
  - name: trajectory_sha256
    dtype: string
  - name: integrity_status
    dtype: string
  - name: attempt_kind
    dtype: string
  - name: is_final_attempt
    dtype: bool
  - name: included_in_leaderboard
    dtype: bool
  - name: retry_index
    dtype: int64
  - name: exception_type
    dtype: string
  - name: cached_input_tokens
    dtype: int64
  - name: reasoning_output_tokens
    dtype: int64
  - name: cost_kind
    dtype: string
  - name: provider_reported_cost_usd
    dtype: float64
  - name: native_trajectory_url
    dtype: string
  - name: native_trajectory_sha256
    dtype: string
  - name: report_url
    dtype: string
  - name: reward_url
    dtype: string
  - name: archive_sha256
    dtype: string
  - name: started_at
    dtype: string
  - name: finished_at
    dtype: string
  - name: parent_final_result_id
    dtype: string
  - name: artifact_manifest_url
    dtype: string
  - name: geometry_score_percent
    dtype: float64
  - name: geometry_status
    dtype: string
  - name: geometry_coverage
    dtype: float64
  - name: geometry_lower_bound_percent
    dtype: float64
  - name: geometry_upper_bound_percent
    dtype: float64
  - name: harness
    dtype: string
  - name: authoring_label
    dtype: string
  - name: candidate_invalid
    dtype: bool
  - name: recording_url
    dtype: string
- config_name: claude_opus_results
  data_files:
  - split: test
    path: viewer/harbor-v1/results/bb865915-d3cc-400f-bda1-0eaf4b3e4b4a.parquet
  features: &id001
  - name: id
    dtype: string
  - name: type
    dtype: string
  - name: reference_id
    dtype: string
  - name: reference_link_status
    dtype: string
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  - name: source_viewer_path
    dtype: string
  - name: source_dataset_revision
    dtype: string
  - name: name
    dtype: string
  - name: reference_set
    dtype: string
  - name: agent_version
    dtype: string
  - name: execution_backend
    dtype: string
  - name: harness_version
    dtype: string
  - name: evaluator_version
    dtype: string
  - name: formal_conformant
    dtype: bool
  - name: evaluation_complete
    dtype: bool
  - name: front_image
    dtype: image
  - name: side_image
    dtype: image
  - name: top_image
    dtype: image
  - name: harbor_job_id
    dtype: string
  - name: harbor_trial_id
    dtype: string
  - name: execution_result_id
    dtype: string
  - name: harbor_job_url
    dtype: string
  - name: harbor_visibility
    dtype: string
  - name: harbor_task_digest
    dtype: string
  - name: asset_payload_revision
    dtype: string
  - name: usd_url
    dtype: string
  - name: candidate_package_url
    dtype: string
  - name: trajectory_url
    dtype: string
  - name: metrics_url
    dtype: string
  - name: candidate_usd_sha256
    dtype: string
  - name: trajectory_sha256
    dtype: string
  - name: integrity_status
    dtype: string
  - name: attempt_kind
    dtype: string
  - name: is_final_attempt
    dtype: bool
  - name: included_in_leaderboard
    dtype: bool
  - name: retry_index
    dtype: int64
  - name: exception_type
    dtype: string
  - name: cached_input_tokens
    dtype: int64
  - name: reasoning_output_tokens
    dtype: int64
  - name: cost_kind
    dtype: string
  - name: provider_reported_cost_usd
    dtype: float64
  - name: native_trajectory_url
    dtype: string
  - name: native_trajectory_sha256
    dtype: string
  - name: report_url
    dtype: string
  - name: reward_url
    dtype: string
  - name: archive_sha256
    dtype: string
  - name: started_at
    dtype: string
  - name: finished_at
    dtype: string
  - name: parent_final_result_id
    dtype: string
  - name: artifact_manifest_url
    dtype: string
  - name: geometry_score_percent
    dtype: float64
  - name: geometry_status
    dtype: string
  - name: geometry_coverage
    dtype: float64
  - name: geometry_lower_bound_percent
    dtype: float64
  - name: geometry_upper_bound_percent
    dtype: float64
  - name: harness
    dtype: string
  - name: authoring_label
    dtype: string
  - name: candidate_invalid
    dtype: bool
  - name: recording_url
    dtype: string
- config_name: claude_opus_attempts
  data_files:
  - split: test
    path: viewer/harbor-v1/attempts/bb865915-d3cc-400f-bda1-0eaf4b3e4b4a.parquet
  features:
  - name: id
    dtype: string
  - name: type
    dtype: string
  - name: reference_id
    dtype: string
  - name: reference_link_status
    dtype: string
  - name: reference_image
    dtype: image
  - name: candidate_image
    dtype: image
  - name: capture_view
    dtype: string
  - name: condition_id
    dtype: string
  - name: asset_id
    dtype: string
  - name: requested_model
    dtype: string
  - name: harness_id
    dtype: string
  - name: skill_set_id
    dtype: string
  - name: repetition
    dtype: int64
  - name: status
    dtype: string
  - name: formal_fidelity_percent
    dtype: float64
  - name: visual_fidelity_percent
    dtype: float64
  - name: kinematic_fidelity_percent
    dtype: float64
  - name: simready_reward
    dtype: float64
  - name: mandatory_passed
    dtype: float64
  - name: mandatory_total
    dtype: float64
  - name: mandatory_failed
    dtype: float64
  - name: mandatory_unknown
    dtype: float64
  - name: mandatory_lower_bound_percent
    dtype: float64
  - name: mandatory_upper_bound_percent
    dtype: float64
  - name: completion_bonus
    dtype: float64
  - name: optional_score_percent
    dtype: float64
  - name: optional_passed
    dtype: float64
  - name: optional_failed
    dtype: float64
  - name: optional_unknown
    dtype: float64
  - name: optional_total
    dtype: float64
  - name: optional_measured
    dtype: float64
  - name: optional_coverage
    dtype: float64
  - name: optional_lower_bound_percent
    dtype: float64
  - name: optional_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_percent
    dtype: float64
  - name: fidelity_rigid_parts_percent
    dtype: float64
  - name: fidelity_joints_percent
    dtype: float64
  - name: fidelity_materials_percent
    dtype: float64
  - name: fidelity_shape_coverage
    dtype: float64
  - name: fidelity_rigid_parts_coverage
    dtype: float64
  - name: fidelity_joints_coverage
    dtype: float64
  - name: fidelity_materials_coverage
    dtype: float64
  - name: fidelity_reference_geometry_status
    dtype: string
  - name: formal_fidelity_status
    dtype: string
  - name: formal_fidelity_earned
    dtype: float64
  - name: formal_fidelity_eligible
    dtype: float64
  - name: formal_fidelity_measured
    dtype: float64
  - name: formal_fidelity_coverage
    dtype: float64
  - name: formal_fidelity_lower_bound_percent
    dtype: float64
  - name: formal_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_fidelity_status
    dtype: string
  - name: visual_fidelity_earned
    dtype: float64
  - name: visual_fidelity_eligible
    dtype: float64
  - name: visual_fidelity_measured
    dtype: float64
  - name: visual_fidelity_coverage
    dtype: float64
  - name: visual_fidelity_lower_bound_percent
    dtype: float64
  - name: visual_fidelity_upper_bound_percent
    dtype: float64
  - name: kinematic_fidelity_status
    dtype: string
  - name: kinematic_fidelity_earned
    dtype: float64
  - name: kinematic_fidelity_eligible
    dtype: float64
  - name: kinematic_fidelity_measured
    dtype: float64
  - name: kinematic_fidelity_coverage
    dtype: float64
  - name: kinematic_fidelity_lower_bound_percent
    dtype: float64
  - name: kinematic_fidelity_upper_bound_percent
    dtype: float64
  - name: visual_appearance_percent
    dtype: float64
  - name: visual_appearance_status
    dtype: string
  - name: visual_appearance_earned
    dtype: float64
  - name: visual_appearance_eligible
    dtype: float64
  - name: visual_appearance_measured
    dtype: float64
  - name: visual_appearance_coverage
    dtype: float64
  - name: visual_appearance_lower_bound_percent
    dtype: float64
  - name: visual_appearance_upper_bound_percent
    dtype: float64
  - name: kinematic_reference_joint_count
    dtype: float64
  - name: kinematic_candidate_joint_count
    dtype: float64
  - name: kinematic_matched_joint_count
    dtype: float64
  - name: kinematic_missing_joint_count
    dtype: float64
  - name: kinematic_extra_joint_count
    dtype: float64
  - name: kinematic_moving_joints_percent
    dtype: float64
  - name: kinematic_moving_joints_status
    dtype: string
  - name: kinematic_moving_joints_earned
    dtype: float64
  - name: kinematic_moving_joints_eligible
    dtype: float64
  - name: kinematic_moving_joints_measured
    dtype: float64
  - name: kinematic_moving_joints_coverage
    dtype: float64
  - name: kinematic_moving_joints_lower_bound_percent
    dtype: float64
  - name: kinematic_moving_joints_upper_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_percent
    dtype: float64
  - name: kinematic_fixed_constraints_status
    dtype: string
  - name: kinematic_fixed_constraints_earned
    dtype: float64
  - name: kinematic_fixed_constraints_eligible
    dtype: float64
  - name: kinematic_fixed_constraints_measured
    dtype: float64
  - name: kinematic_fixed_constraints_coverage
    dtype: float64
  - name: kinematic_fixed_constraints_lower_bound_percent
    dtype: float64
  - name: kinematic_fixed_constraints_upper_bound_percent
    dtype: float64
  - name: fidelity_shape_earned
    dtype: float64
  - name: fidelity_shape_eligible
    dtype: float64
  - name: fidelity_shape_measured
    dtype: float64
  - name: fidelity_shape_status
    dtype: string
  - name: fidelity_rigid_parts_earned
    dtype: float64
  - name: fidelity_rigid_parts_eligible
    dtype: float64
  - name: fidelity_rigid_parts_measured
    dtype: float64
  - name: fidelity_rigid_parts_status
    dtype: string
  - name: fidelity_joints_earned
    dtype: float64
  - name: fidelity_joints_eligible
    dtype: float64
  - name: fidelity_joints_measured
    dtype: float64
  - name: fidelity_joints_status
    dtype: string
  - name: fidelity_materials_earned
    dtype: float64
  - name: fidelity_materials_eligible
    dtype: float64
  - name: fidelity_materials_measured
    dtype: float64
  - name: fidelity_materials_status
    dtype: string
  - name: fidelity_shape_precision
    dtype: float64
  - name: fidelity_shape_recall
    dtype: float64
  - name: fidelity_shape_samples_each_direction
    dtype: float64
  - name: fidelity_rigid_parts_geometry_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_percent
    dtype: float64
  - name: fidelity_rigid_parts_structure_earned
    dtype: float64
  - name: fidelity_rigid_parts_structure_eligible
    dtype: float64
  - name: fidelity_joints_reference_count
    dtype: float64
  - name: fidelity_joints_candidate_count
    dtype: float64
  - name: inference_calls_used
    dtype: float64
  - name: validation_calls_used
    dtype: float64
  - name: model_request_errors
    dtype: float64
  - name: elapsed_seconds
    dtype: float64
  - name: model_request_seconds
    dtype: float64
  - name: input_tokens
    dtype: float64
  - name: output_tokens
    dtype: float64
  - name: total_tokens
    dtype: float64
  - name: inference_cost_usd
    dtype: float64
  - name: compute_cost_usd
    dtype: float64
  - name: total_cost_usd
    dtype: float64
  - name: authoring_protocol
    dtype: string
  - name: capture_evaluator_version
    dtype: string
  - name: fidelity_evaluator_version
    dtype: string
  - name: max_output_tokens
    dtype: int64
  - name: output_limit
    dtype: string
  - name: reasoning_effort
    dtype: string
  - name: run_id
    dtype: string
  - name: source_viewer_path
    dtype: string
  - name: source_dataset_revision
    dtype: string
  - name: name
    dtype: string
  - name: reference_set
    dtype: string
  - name: agent_version
    dtype: string
  - name: execution_backend
    dtype: string
  - name: harness_version
    dtype: string
  - name: evaluator_version
    dtype: string
  - name: formal_conformant
    dtype: bool
  - name: evaluation_complete
    dtype: bool
  - name: front_image
    dtype: image
  - name: side_image
    dtype: image
  - name: top_image
    dtype: image
  - name: harbor_job_id
    dtype: string
  - name: harbor_trial_id
    dtype: string
  - name: execution_result_id
    dtype: string
  - name: harbor_job_url
    dtype: string
  - name: harbor_visibility
    dtype: string
  - name: harbor_task_digest
    dtype: string
  - name: asset_payload_revision
    dtype: string
  - name: usd_url
    dtype: string
  - name: candidate_package_url
    dtype: string
  - name: trajectory_url
    dtype: string
  - name: metrics_url
    dtype: string
  - name: candidate_usd_sha256
    dtype: string
  - name: trajectory_sha256
    dtype: string
  - name: integrity_status
    dtype: string
  - name: attempt_kind
    dtype: string
  - name: is_final_attempt
    dtype: bool
  - name: included_in_leaderboard
    dtype: bool
  - name: retry_index
    dtype: int64
  - name: exception_type
    dtype: string
  - name: cached_input_tokens
    dtype: int64
  - name: reasoning_output_tokens
    dtype: int64
  - name: cost_kind
    dtype: string
  - name: provider_reported_cost_usd
    dtype: float64
  - name: native_trajectory_url
    dtype: string
  - name: native_trajectory_sha256
    dtype: string
  - name: report_url
    dtype: string
  - name: reward_url
    dtype: string
  - name: archive_sha256
    dtype: string
  - name: started_at
    dtype: string
  - name: finished_at
    dtype: string
  - name: parent_final_result_id
    dtype: string
  - name: artifact_manifest_url
    dtype: string
  - name: geometry_score_percent
    dtype: float64
  - name: geometry_status
    dtype: string
  - name: geometry_coverage
    dtype: float64
  - name: geometry_lower_bound_percent
    dtype: float64
  - name: geometry_upper_bound_percent
    dtype: float64
  - name: harness
    dtype: string
  - name: authoring_label
    dtype: string
  - name: candidate_invalid
    dtype: bool
  - name: recording_url
    dtype: string
- config_name: astra62_results
  data_files:
  - split: test
    path: viewer/harbor-v1/results/03d80d61-938f-40cb-9ea7-31cd51e63b3b.parquet
  features: *id001
- config_name: astra62_attempts
  data_files:
  - split: test
    path: viewer/harbor-v1/attempts/03d80d61-938f-40cb-9ea7-31cd51e63b3b.parquet
  features: *id001
version: 1.0.0
simreadybench_viewer: 3
tags:
- benchmark
- evaluation
- results
- 3d
- simready
- rl-environment
- harbor
task_categories:
- image-to-3d
- text-to-3d
---
<div align="center">
  <h1>SimReadyBench</h1>
  <p><strong>A benchmark for simulation-ready asset reconstruction</strong></p>
  <p>
    <a href="https://chrisvoncsefalvay.com">Chris von Csefalvay</a>,
    Pranav Doma, Achyuthan Unni Krishnan and
    <a href="https://github.com/tfoldi">Tamas Foldi</a>
  </p>
  <p><a href="https://www.hcltech.com/">HCLTech</a></p>
  <p>
    <a href="https://hcltech-robotics.github.io/simreadybench/"><img src="https://img.shields.io/badge/Project-page-006B73?style=flat-square" alt="Project page"></a>
    <a href="https://hub.harborframework.com/datasets/hcltech-robotics/simreadybench"><img src="https://img.shields.io/badge/Harbor-Hub-006B73?style=flat-square" alt="SimReadyBench on Harbor Hub"></a>
    <a href="https://github.com/hcltech-robotics/simreadybench"><img src="https://img.shields.io/badge/Code-GitHub-24292F?style=flat-square" alt="Code on GitHub"></a>
    <a href="https://huggingface.co/datasets/hcltech-robotics/simreadybench"><img src="https://img.shields.io/badge/Dataset-assets_and_results-567A9A?style=flat-square" alt="Dataset and results on Hugging Face"></a>
    <a href="#scores"><img src="https://img.shields.io/badge/Scoring-guide-5B6573?style=flat-square" alt="Scoring guide"></a>
  </p>
  <p>
    <a href="https://huggingface.co/datasets/hcltech-robotics/simreadybench/blob/main/CODE-LICENSE.txt"><img src="https://img.shields.io/badge/Code-MIT-5B6573?style=flat-square" alt="Code: MIT licence"></a>
    <a href="https://huggingface.co/datasets/hcltech-robotics/simreadybench/blob/main/NVIDIA-ASSET-LICENSE.txt"><img src="https://img.shields.io/badge/Source_assets-CC_BY_4.0-5B6573?style=flat-square" alt="Source assets: CC BY 4.0 licence"></a>
  </p>
</div>

SimReadyBench tests whether AI agents can reconstruct simulation-ready OpenUSD objects from one image, an object description and dimensions. NV100 contains 100 objects with their source assets, task inputs and evaluation data.

**Formal fidelity is the primary score:** it measures structural, physical and semantic compliance with the SimReady profile. Visual fidelity measures geometry and appearance together. Kinematic fidelity measures articulation separately. All three use a 0–100 scale; there is no combined overall score.

[Browse the 100 tasks](https://huggingface.co/datasets/hcltech-robotics/simreadybench/viewer/tasks/nv100) · [Explore results](https://huggingface.co/datasets/hcltech-robotics/simreadybench/viewer/results/test) · [Reference objects](https://huggingface.co/datasets/hcltech-robotics/simreadybench/viewer/references/nv100) · [Run the Harbor tasks](https://hub.harborframework.com/datasets/hcltech-robotics/simreadybench)

## Leaderboard

Formal, visual and kinematic fidelity are scored separately on a 0–100 scale. **Formal fidelity is the primary metric.** Values are point estimates from measured results.

| Model | Reasoning | Harness | Formal % | Optional criteria (%) | Visual % | Kinematic % | pass@1 % | pass@3 % | pass^3 % | Tokens/asset | Inference $/asset | $/formal point | Trial min/asset |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ChatGPT 6.1 Sol | high | Codex | **100.00** | 72.84 | 56.86 | 3.68 | 100.00 | 100.00 | 100.00 | 1,990,604 | $0.7072 | $0.007072 | 14.39 |
| ChatGPT 6.1 Terra | high | Codex | **100.00** | 70.62–70.64 | 54.03 | 2.79 | 100.00 | 100.00 | 100.00 | 1,653,681 | $0.2735 | $0.002735 | 7.76 |
| ChatGPT 6.1 Terra | medium | Codex + CAD/build123d | **100.00** | 70.89 | 54.11 | 0.71 | 100.00 | 100.00 | 100.00 | 3,917,477 | $0.3961 | $0.003961 | 8.56 |
| ChatGPT 6.1 Sol | medium | Codex + CAD/build123d | **100.00** | 73.47 | 55.56 | 3.00 | 100.00 | 100.00 | 100.00 | 3,369,249 | $0.7383 | $0.007383 | 9.45 |
| ChatGPT 6.1 Sol | medium | Codex | **99.98** | 73.22–73.24 | 53.66 | 3.14 | 99.67 | 100.00 | 99.00 | 1,064,313 | $0.4125 | $0.004126 | 9.32 |
| ChatGPT 6.2 Astra | low | Codex | **99.57** | 72.63–72.93 | 59.08 | 5.35 | 94.33 | 100.00 | 84.00 | 276,342 | $0.5796 | $0.005821 | 4.78 |
| ChatGPT 6.1 Sol | low | Codex | **97.69** | 73.58–73.61 | 51.17 | 2.44 | 71.33 | 96.00 | 39.00 | 478,511 | $0.2065 | $0.002114 | 5.86 |
| Claude Opus 5.5 | low | Claude Code | **97.12** | 73.77 | 51.19 | 2.447 | 67.00 | 94.00 | 37.00 | 381,567 | $0.3126 | $0.003218 | 4.10 |
| ChatGPT 6.1 Terra | low | Codex | **91.13** | 69.90–70.03 | 47.81 | 0.87 | 2.00 | 6.00 | 0.00 | 359,013 | $0.0969 | $0.001064 | 4.40 |
| DeepSeek V4.1 Flash (1017) | none | Terminus 2 | **86.32** | 71.64–73.23 | 35.36 | 0.052 | 2.33 | 6.00 | 0.00 | 2,242,278 | $0.0274 | $0.000317 | 10.98 |
| DeepSeek V4.1 Flash (1017) | none | Terminus 2 + CAD/build123d | **86.26** | 64.42–64.90 | 37.61 | 0.093 | 53.67 | 87.00 | 13.00 | 3,468,986 | $0.0250 | $0.000290 | 13.92 |
| Claude Sonnet 5.5 | low | Claude Code | **83.60** | 70.02 | 50.06 | 0.66 | 0.00 | 0.00 | 0.00 | 93,819 | $0.0578 | $0.000691 | 3.28 |
| NVIDIA Nemotron 3.5 Super VL | none | Terminus 2 | **76.69** | 68.33–69.63 | 21.52 | 0.005 | 0.00–1.67 | 0.00–5.00 | 0.00 | 2,511,512 | $0.3357 | $0.004377 | 11.18 |

Optional criteria show the percentage of optional checks passed; ranges retain unknown checks. They do not affect formal fidelity.

Measurement coverage varies by configuration. Missing measurements retain explicit unknowns and bounds; the tables and linked reports preserve these distinctions.

Pass means all 46 mandatory checks pass. pass@3: 1 − C(n−c, 3)/C(n, 3); pass^3: C(c, 3)/C(n, 3), averaged per object. n = 3 for Codex, Claude Code and both Terminus 2 conditions; n = 4 for the earlier Codex + CAD/build123d conditions; c is the number of mandatory passes.

Cost per formal point is inference cost per asset divided by mean formal fidelity. Inference cost uses final retained outputs, with one cost per final item. Retry inference spend is reported separately in JSON and CSV, including unknown retry costs. Tokens and trial time retain their retry-inclusive scope. Complete cost coverage describes measurement availability, not invoice verification: original Codex amounts are Harbor-reported with an unverified basis; CAD Codex amounts are estimated under openai-standard-global-30m and its retained assumptions. Other configurations retain their recorded cost kinds.

<details>
<summary>Token breakdown per asset</summary>

| Model | Reasoning | Harness | Total | Input | Output | Cached input |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| ChatGPT 6.2 Astra | low | Codex | 276,341.51 | 271,434.30 | 4,907.22 | 242,808.57 |
| ChatGPT 6.1 Sol | high | Codex | 1,990,603.84 | 1,959,382.44 | 31,221.40 | 1,873,388.42 |
| ChatGPT 6.1 Terra | high | Codex | 1,653,681.07 | 1,633,905.19 | 19,775.88 | 1,556,437.42 |
| ChatGPT 6.1 Terra | medium | Codex + CAD/build123d | 3,917,476.69 | 3,901,989.54 | 15,487.15 | 3,798,976.06 |
| ChatGPT 6.1 Sol | medium | Codex + CAD/build123d | 3,369,249.31 | 3,351,437.94 | 17,811.38 | 3,257,605.53 |
| ChatGPT 6.1 Sol | medium | Codex | 1,064,313.18 | 1,045,908.96 | 18,404.22 | 989,904.26 |
| ChatGPT 6.1 Sol | low | Codex | 478,511.38 | 470,783.68 | 7,727.70 | 436,238.10 |
| ChatGPT 6.1 Terra | low | Codex | 359,012.89 | 353,438.26 | 5,574.64 | 310,615.98 |
| DeepSeek V4.1 Flash (1017) | none | Terminus 2 | 2,242,278.06 | 2,210,364.42 | 31,913.65 | 2,012,997.93 |
| DeepSeek V4.1 Flash (1017) | none | Terminus 2 + CAD/build123d | 3,468,985.56 | 3,434,797.42 | 34,188.14 | 3,300,037.55 |
| Claude Opus 5.5 | low | Claude Code | 381,567.07 | 374,666.49 | 6,900.59 | 353,221.31 |
| Claude Sonnet 5.5 | low | Claude Code | 93,819.46 | 91,460.50 | 2,358.97 | 80,386.77 |
| NVIDIA Nemotron 3.5 Super VL | none | Terminus 2 | 2,511,512.17 | 2,464,376.29 | 47,135.88 | 2,031,610.29 |

Total = input + output. Cached input is already included in input.

</details>

[Benchmark JSON](https://huggingface.co/datasets/hcltech-robotics/simreadybench/blob/main/leaderboard.json) · [Sortable leaderboard](https://hcltech-robotics.github.io/simreadybench/#leaderboard) · [CSV](https://huggingface.co/datasets/hcltech-robotics/simreadybench/resolve/main/results/harbor/03d80d61-938f-40cb-9ea7-31cd51e63b3b/presentation/leaderboard.csv) · [JSON](https://huggingface.co/datasets/hcltech-robotics/simreadybench/resolve/main/results/harbor/03d80d61-938f-40cb-9ea7-31cd51e63b3b/presentation/leaderboard.json)

### Quality and efficiency

The frontier shows configurations that cannot be improved on one axis without losing on the other. Scores use the same measured object/repetition pairs across configurations. Marker colours and initials identify model families. An outer ring identifies a custom agent. Frontier markers are filled with white initials; dominated markers are outlined with coloured initials.

![Pareto frontiers for fidelity against inference cost per asset](https://huggingface.co/datasets/hcltech-robotics/simreadybench/resolve/main/results/harbor/03d80d61-938f-40cb-9ea7-31cd51e63b3b/presentation/pareto-cost.svg)

![Pareto frontiers for fidelity against trial time per asset](https://huggingface.co/datasets/hcltech-robotics/simreadybench/resolve/main/results/harbor/03d80d61-938f-40cb-9ea7-31cd51e63b3b/presentation/pareto-time.svg)

![Pareto frontiers for fidelity against tokens per asset](https://huggingface.co/datasets/hcltech-robotics/simreadybench/resolve/main/results/harbor/03d80d61-938f-40cb-9ea7-31cd51e63b3b/presentation/pareto-tokens.svg)

Inference cost uses final retained outputs. Tokens and trial time include retries. Retry spend and hosted compute are separate.

[Interactive charts](https://hcltech-robotics.github.io/simreadybench/#pareto) · [Chart data](https://huggingface.co/datasets/hcltech-robotics/simreadybench/resolve/main/results/harbor/03d80d61-938f-40cb-9ea7-31cd51e63b3b/presentation/pareto.json)

## Scores

### Formal fidelity

The primary compliance score uses the 46 mandatory requirements of [NVIDIA SimReady Robotics-Prop 4.0.0](https://github.com/NVIDIA/simready-foundation/blob/main/nv_core/sr_specs/docs/guides/profiles_validation_workflow.md):

```text
Formal = 95 × passed mandatory requirements / 46
         + 5 if all 46 requirements pass
```

The requirements cover hierarchy, naming, units, mesh properties, materials, semantics, collision and rigid-body configuration, and thumbnail metadata. Each requirement counts once, regardless of how many findings it produces. A score of 100 requires all 46 to pass. Optional requirements are reported separately and do not alter formal fidelity.

### Visual fidelity

Visual fidelity combines geometry similarity `G` with rendered appearance similarity `A`:

```text
Visual = sqrt(G × A)
Appearance = mean(four foreground RGB SSIM scores)
```

Each appearance score is structural similarity (SSIM) over the union of reference and candidate foreground pixels, clipped to 0–1 and expressed as a percentage. The four fixed comparison views use a shared whole-object alignment. Appearance is a component of visual fidelity, not an alternative name for it.

Geometry measures bidirectional surface agreement at the reference scale, without scale fitting. Evaluator 2.2.0 uses 65,536 area-weighted surface samples per object: directional credit is `mean(1 / (1 + (distance / band)^2))`, with a band of 2% of the reference cloud's 1st–99th-percentile bounding-box diagonal. `G` is 100 times the harmonic mean of the two directional credits.

### Kinematic fidelity

Kinematic fidelity measures recovered joints and the relative motion their constraints permit. Matched joint quality combines motion agreement, travel-range agreement and limit-pattern agreement. Missing joints lose credit; extra joints increase the denominator.

```text
Group score = 100 × 2 × sum(matched joint quality)
              / (reference joint count + candidate joint count)
```

Moving joints and fixed constraints are scored separately. Their geometric mean gives kinematic fidelity when both groups apply; a single applicable group supplies the score directly. Motion is compared at 17 deterministic probe states on common reference-body landmarks.



## Run NV100 with Harbor

For local execution, use Linux x86_64, Python 3.12, Docker Engine and Docker Compose. Tasks request four CPUs and 8 GiB for the agent environment, with a separate four-CPU, 16 GiB verifier. Choose concurrency to fit the host.

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install harbor==0.24.0
harbor auth login
```

Set the credentials required by your model provider, such as `OPENAI_API_KEY` for OpenAI. Select the agent and model, then run all 100 tasks and upload the results:

```sh
AGENT=codex
MODEL=openai/gpt-6.1-terra

harbor run \
  -d hcltech-robotics/simreadybench \
  -a "$AGENT" -m "$MODEL" \
  --n-attempts 1 --n-concurrent 1 \
  --max-retries 3 --upload
```

Change `AGENT` and `MODEL` for another [supported agent](https://docs.harborframework.com/agents/pre-integrated-agents). `--n-attempts` sets scored attempts per task; `--max-retries` limits exception retries. Increase `--n-concurrent` for parallel execution. `--upload` sends trial results, trajectories and artefacts to Harbor Hub; uploads are private by default.

Use the same command with `--dry-run` to check the configuration without running trials. Unversioned dataset names select the latest release, currently evaluator 2.2.0. For hosted execution and provider-secret configuration, see [Harbor's run guide](https://docs.harborframework.com/jobs/run-a-job).

Each task supplies one observation image and its brief. The agent authors a self-contained package with `asset.usd` at its root and can request up to five formal-validation feedback calls. Final visual evaluation uses four separate comparison views. Complete trajectories are required; retrieving or importing external USD assets is a protocol failure. Locally authored USD and task-provided inputs are allowed.

## Use the data

[Browse tasks](https://huggingface.co/datasets/hcltech-robotics/simreadybench/viewer/tasks/nv100) · [Browse results](https://huggingface.co/datasets/hcltech-robotics/simreadybench/viewer/results/test) · [Reference objects](https://huggingface.co/datasets/hcltech-robotics/simreadybench/viewer/references/nv100) · [Published runs and rollouts](https://huggingface.co/datasets/hcltech-robotics/simreadybench/tree/main/results/harbor)

The default `tasks/nv100` view contains one row per object, with its observation image, instruction, dimensions, reference comparison images and Harbor task link. The observation and task brief are agent inputs; reference images and source assets support evaluation.

Use the configuration selector to browse final reconstruction results or executions including retries. Final-result views are named `results` or `<run>_results`; execution views are named `result_attempts` or `<run>_attempts`. The example below loads the tasks and references and combines the final-result views across current benchmark runs.

```python
from datasets import concatenate_datasets, get_dataset_config_names, load_dataset

repo = "hcltech-robotics/simreadybench"
tasks = load_dataset(repo, "tasks", split="nv100")
references = load_dataset(repo, "references", split="nv100")

result_configs = [
    name for name in get_dataset_config_names(repo)
    if name == "results" or (name.endswith("_results") and not name.startswith("legacy_"))
]
results = concatenate_datasets([
    load_dataset(repo, name, split="test") for name in result_configs
])

by_id = {row["id"]: row for row in references}
reference = by_id[results[0]["reference_id"]]
```

Join results to tasks or references using `reference_id`. Filter by `requested_model`, `condition_id` or `harbor_job_id` to select a model, configuration or run.

Each result links to its available scores, generated assets and rollouts. Trial folders follow `results/harbor/<harbor_job_id>/<harbor_trial_id>/`. Use the trajectory and recording links to inspect an agent's reconstruction process. Download USD dependencies together with the entry point.

Benchmark code is [MIT-licensed](https://huggingface.co/datasets/hcltech-robotics/simreadybench/blob/main/CODE-LICENSE.txt). NVIDIA source assets retain their [CC BY 4.0 licence and attribution](https://huggingface.co/datasets/hcltech-robotics/simreadybench/blob/main/NVIDIA-ASSET-LICENSE.txt).


## Citation

```bibtex
@software{simreadybench2026,
  title = {SimReadyBench: Evaluating models, harnesses and skills
           for simulation-ready asset generation},
  author = {von Csefalvay, Chris and Doma, Pranav and
            Unni Krishnan, Achyuthan and Foldi, Tamas},
  organization = {HCLTech},
  year = {2026},
  version = {1.0.0},
  url = {https://github.com/hcltech-robotics/simreadybench}
}
```
