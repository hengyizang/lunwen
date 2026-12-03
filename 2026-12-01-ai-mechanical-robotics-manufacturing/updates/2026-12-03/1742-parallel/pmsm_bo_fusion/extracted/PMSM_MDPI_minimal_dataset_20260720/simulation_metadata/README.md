# PMSM Fault-Diagnosis Dataset Generator (MATLAB)

Generates the 5 dataset splits `(X_ref, X_diag, y, motor_params, disturbance_type)`
specified in `MATLAB_AI_INSTRUCTIONS.md`, for the two-stage BO-Fusion-PINN PMSM
fault-diagnosis project.

## Run

```matlab
main        % generates + verifies all 5 splits into ./matlab_data/
```

or from a shell: `matlab -batch "main"`

Tested on MATLAB R2025b. Full run ~106 s on the dev machine. No toolboxes
required beyond base MATLAB (`ode45`).

## Output (`matlab_data/`)

| File | N | Param perturbation |
|---|---|---|
| `train.mat`        | 2000 | ±10% |
| `val.mat`          | 500  | ±10% |
| `test_id.mat`      | 500  | ±10% |
| `test_ood_mid.mat` | 500  | ±20% |
| `test_ood_far.mat` | 500  | ±30% |

Each file (`-v7.3` / HDF5) contains:

- `X_ref`  `(N, 300, 5)` single — healthy reference window (ε = [0,0])
- `X_diag` `(N, 300, 5)` single — diagnostic window (true ε)
- `y`      `(N, 2)` single — `[eps_R, eps_psi]`
- `motor_params` `(N, 1)` struct array — `R_s, L_d, L_q, psi_f` (ground truth; **do not feed the network**)
- `disturbance_type` `(N, 1)` cell — `'speed_step' | 'load_step' | 'voltage_step'`

Channel order (axis 3): **`[u_d, u_q, i_d, i_q, omega_e]`**, all per-unit
(`U_base=50 V`, `I_base=10 A`, `omega_base≈628.32 rad/s`).

For each sample, `X_ref` and `X_diag` share the **same motor params** and the
**same working-condition drive functions**; they differ only in the fault
(0 vs ε) and in the measurement-noise seed.

## PyTorch conversion (`pt_data/`)

The `.mat` files are `-v7.3` (HDF5), so **`scipy.io.loadmat` cannot read them** —
use the provided converter (it reads with `h5py`, undoes the HDF5 dimension
reversal, and dereferences the struct/cell arrays):

```bash
python mat_to_pt.py                 # matlab_data/*.mat -> pt_data/*.pt (all 5 splits)
python mat_to_pt.py --check-only    # validate the .mat round-trip without torch
python verify_pt.py                 # independently verify the .pt files
```

Each `pt_data/<split>.pt` is a single dict (load with
`torch.load(path, weights_only=True)` — the payload is tensors + builtins only):

```python
{
  'X_ref':  FloatTensor (N, 300, 5),   # per-unit; channels [u_d, u_q, i_d, i_q, omega_e]
  'X_diag': FloatTensor (N, 300, 5),   # per-unit; same channel order
  'y':      FloatTensor (N, 2),        # [eps_R, eps_psi]
  'motor_params': {                    # GROUND TRUTH -- do NOT feed the network
      'R_s':   FloatTensor (N,),
      'L_d':   FloatTensor (N,),
      'L_q':   FloatTensor (N,),
      'psi_f': FloatTensor (N,),
  },
  'disturbance_type': list[str] (len N),   # 'speed_step' | 'load_step' | 'voltage_step'
  'meta': {
      'channels': ['u_d', 'u_q', 'i_d', 'i_q', 'omega_e'],   # axis-2 order
      'U_base': 50.0, 'I_base': 10.0, 'omega_base': 628.3185, 'dt': 1e-4,
      'split': '<name>', 'source_file': '<split>.mat',
      'note': 'per-unit signals; motor_params are ground truth -- do not feed the network',
  },
}
```

Channel order on the last axis is identical to the `.mat`:
**index 0=`u_d`, 1=`u_q`, 2=`i_d`, 3=`i_q`, 4=`omega_e`**, all per-unit. Tensors
are `float32`. Dimension order is `(sample, time, channel)`.

## Files

| File | Spec section |
|---|---|
| `constants.m` | §1 — all hard constants (returned as a struct; values verbatim) |
| `smooth_step.m` | §3.1 — C2 5th-order step `6s⁵−15s⁴+10s³` |
| `add_voltage_jitter.m`, `make_jitter_state.m` | §3.2 — σ=0.5 V, 200 Hz 3-sine jitter |
| `steady_state_currents.m` | §2.2 — analytic steady-state initial condition |
| `make_speed_step.m`, `make_load_step.m`, `make_voltage_step.m` | §3.3–3.5 — three working conditions |
| `simulate_window.m` | §5 — `ode45` (RelTol 1e-6, AbsTol 1e-8); current noise added after integration |
| `generate_dataset.m` | §4 — main loop + per-unit normalization |
| `verify_dataset.m` | §6 — 5 sanity checks (physics residual is the key one) |
| `main.m` | §7 — one-click entry; writes `verify_log.txt` via diary |
| `mat_to_pt.py` | `.mat` (v7.3/HDF5) → `.pt` converter (`h5py`; `--check-only` works without torch) |
| `verify_pt.py` | independent `.pt` verifier (structure, physics residual, exact match vs `.mat`) |

## Two implementation notes (no numeric value changed)

1. `constants.m` is a **function** returning a struct, not a bare script —
   MATLAB functions do not inherit a script workspace, so every helper calls
   `C = constants();`.
2. `motor_params` is preallocated with `repmat(struct(...), N, 1)` so assigning
   a full 4-field struct succeeds and the array has the required `(N,1)` shape.

## Verification

`verify_dataset` runs after every split (log in `matlab_data/verify_log.txt`):

1. Shapes `(N,300,5)`, `(N,2)`
2. Value range `|X|<5`, `y∈[0,1]`
3. Heavy-fault ratio ≈ 0.2 (±0.07)
4. **Physics residual** of the d-q equations on `X_ref` — observed mean ≈ 0.6–1.1 V
   (≪ threshold 5), set by measurement noise propagated through the
   central-difference `di/dt`. This is the check that exposes simulation bugs.
5. Disturbance balance (each type > 25% of N)

Signal stats match the Python pilot: `X_diag` mean ≈ 0.10, std ≈ 0.43.
