# Low-cost phone-and-ToF reconstruction of a robot workspace

Miroslav Jaroš, Tomáš Pitner and Viktor Hejčík

This release accompanies the Machine Vision and Applications article *Low-cost phone-and-ToF reconstruction of a robot workspace: how depth supervision and evaluation choices affect geometric fidelity* and its online resources. Record DOI: 10.5281/zenodo.24755681. The numerical files refer to the 2 December 2026 manuscript and supplementary tables.

## Downloads

| File | Contents |
| --- | --- |
| `scan13m_train01.zip` | First training session, 1,457 frames |
| `scan13m_train02.zip` | Second training session, 500 frames |
| `scan13m_eval.zip` | Separate evaluation session, 1,347 frames |
| `scan13m_split_poses_metadata.zip` | Fixed split, camera calibration, original and realigned poses, realignment diagnostics and capture manifests |
| `mva_training_code.zip` | Splatfacto-depth training plug-in, data preparation and PixelScan capture code |
| `mva_evaluation_code.zip` | Capture evaluation and train-only initialization, gate patch, checks, MuSHRoom converters and evaluators, plot and TSDF mesh measurement scripts |
| `mva_numeric_reproduction.zip` | Metrics, checkpoint trajectories, model inventory, supplementary tables, rangefinder readings, TSDF mesh A, length estimates and figure inputs |

Each recording includes RGB images, registered 16-bit depth in millimetres, normalized amplitude stored as 16-bit PNG values, glass masks and the masks used by the data loader. The depth-valid evaluation subset in Table 1 contains 1,342 of the 1,347 evaluation frames. The release uses the original 3840 × 2160 raster and scales it at load time to 960 × 540. The archival `images_2`, `depth_2` and `masks_2` are redundant 2× downsampled rasters. The archival `masks_glass_stale` contains superseded glass annotations. The frozen source manifest describes the complete source tree. `protocol/MANIFEST-included.sha256-size-path` gives the released files and their digests. One internal calibration path was removed from each pose JSON. `protocol/source_metadata_receipt.json` records the source and released digests. The poses, camera parameters and relative asset paths are preserved.

Use an extractor with ZIP64 support. Extract the four capture ZIPs into the same empty destination, and keep the code and numerical archives in separate directories.

```sh
for archive in scan13m_train01.zip scan13m_train02.zip scan13m_eval.zip scan13m_split_poses_metadata.zip; do
  unzip "$archive" -d capture
done
unzip mva_evaluation_code.zip -d code
unzip mva_training_code.zip -d training_code
unzip mva_numeric_reproduction.zip -d numeric
python3 code/reproduction/verify_release.py --root .
python3 -I numeric/verify_tables.py
```

`MANIFEST.sha256` gives SHA-256 values for complete downloads and for individual entries, using `archive.zip::member` for the latter. The manifest can be checked with the command above.

## Depth and pose preparation

The published registered depth maps already include the sparse-depth repair. The original 4K projection used a one-pixel splat radius. Gaps could admit background depths. `repair_sparse_depth.py` reproduces the repair on unrepaired registered PNGs if those inputs are available. With `--radius 3 --min-support 3`, the window is 7 × 7. A valid pixel is invalidated when its depth exceeds the local valid minimum by more than the greater of 7% of that minimum and 80 mm, and the window contains at least four valid samples. A pixel that was already invalid is filled with the valid minimum when the window contains at least three valid samples. `--write` applies the repair and retains the input maps in `depth_splat1_raw`. Run it on a copy of the unrepaired maps. The sensor's native ToF samples were unavailable for reprojecting the capture.

`transforms.json` contains the realigned poses used in the article. `transforms_arcore_raw.json` contains the original ARCore estimates. `transforms_premask.json` records the poses before mask paths were applied. The two archival point clouds, `sparse_pc.ply` and `sparse_pc_arcore_raw.ply`, describe the combined capture. The measured training uses a point cloud rebuilt from training frames only.

## Evaluate a checkpoint

Use Python 3.10 or later for the arithmetic check. Checkpoint evaluation uses the paper's training environment, Nerfstudio 1.1.5, PyTorch 2.2.2 with CUDA 12.1, gsplat 1.4.0 and the pinned Splatfacto-depth implementation. To repeat a checkpoint evaluation, supply its configuration and weights, install the plug-in from `mva_training_code.zip` in that environment, and prepare a working copy of the capture. The plug-in includes the aligned data adapter and the depth-loss implementation. See the guide in the training archive for source provenance and the gate patch required by threshold-matrix checkpoints.

```sh
python3 -m pip install --no-deps -e training_code/training/sfd
python3 code/scan13m/prepare_dataset.py --dataset capture/scan_depth13m_4k \
  --protocol capture/protocol --output scan13m_working
python3 code/scan13m/evaluate_rgb_depth.py --dataset scan13m_working \
  --config "$CONFIG" --checkpoint-dir "$CHECKPOINTS" \
  --output evaluation.json --variant full_rgb_only --seed 44 --expected-eval-count 1347
```

For a new training initialization, run `code/scan13m/build_train_only_initialization.py --dataset scan13m_working --source-root training_code` before training. Use the published aligned dataset adapter and the gate patch for the corresponding variants. Run any evaluator with `--help` for its required inputs. The capture-only release validator is `prepare_dataset.py`. The separate original `validate_dataset.py` enforces the full frozen source tree, including archival derivatives.

Obtain the MuSHRoom `vr_room` and `honka` Kinect captures and Faro references from the dataset authors. The paper cites Ren et al., WACV 2024, DOI 10.1109/WACV57701.2024.00445. The converter keeps the official long-capture test list out of training and uses the complete short capture as the primary held-out trajectory. Use the corresponding `convert_mushroom_kinect.py` and `evaluate_mushroom.py` under `code/mushroom/`. The coverage utility derives synthetic admission masks for the restricted-depth variant. The room-specific contracts record the input archives and their digests.

## Reproduce the reported numbers and plots

`numeric/MAPPING.csv` links the paper and online-resource items to metrics and code. Metric paths are relative to the numerical archive, and script paths to the code archive. `MODELS.csv` records the seed, training arm, gate and metrics for the 78 scan13m models and 39 MuSHRoom models. Each input fingerprint is the hash of the corresponding `MODEL_INPUTS.json` object encoded as UTF-8 JSON with sorted keys, compact separators and ASCII escaping. Where recorded, these objects include configuration and initialization evidence. `MODEL_METRICS_SHA256.json` gives digests of the bundled metric files. Checkpoint identifiers and trajectories are included for comparison. Numerical reproduction runs on a CPU from stored measurements.

```sh
export MVA_NUMERIC_ROOT="$PWD/numeric"
export MVA_FIGURE_OUTPUT="$PWD/regenerated_figures"
export MVA_LENGTH_OUTPUT="$PWD/regenerated_lengths"
python3 code/reproduction/make_aggregate_figures.py
python3 code/reproduction/render_figure2.py
python3 code/reproduction/make_support_figure.py
python3 code/reproduction/align_tsdf_mesh.py --alignment numeric/lengths/alignment.json
python3 code/reproduction/measure_tsdf_lengths.py
```

Plotting uses NumPy, Matplotlib, Pillow, Liberation Sans and Ghostscript. The mesh scripts use Open3D. The published alignment keeps the original geometric frame when resampling the mesh. The rendered reference figures are supplied with the numerical inputs. Rendering can vary with plotting and font versions.

## Licenses

The capture data, metadata and numerical outputs are licensed under Creative Commons Attribution 4.0 International. Miroslav Jaroš holds the copyright to the original code (© 2026) and licenses it under MIT. The copyright and license of the reused depth-loss file `scan13m/edge_aware_log_l1.py` remain under Apache License 2.0. That file is derived from DN-Splatter commit `97588b4290128ce7ba6fdbfaac3020b42b17de4c` and retains its original notice. See the included license texts.
