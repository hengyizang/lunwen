"""Preprocess DUDU-BLDC 1.5 recordings into the analysis-ready feature table.

This script reads 50 raw DASYLab CSV files from ``data/input/`` and produces
a feature table identical
in column layout to the published DUDU-BLDC ``motors.csv``.

Usage::

    python scripts/processing/preprocess_recordings.py

The output is written to ``data/analysis/motors_dudu_bldc_1_5.csv``.

Feature extraction follows the DUDU-BLDC preprocessing notebook exactly:
- 8 time-domain features per signal (mean, std, max, rms, peak_to_peak,
  skew, kurtosis, crest_factor)
- 5 frequency-domain features per signal (Frequency Center, Spectrum Area,
  Amp @ 1x RPM, Amp @ 2x RPM, Amp @ 3x RPM)
- 2 signals: CURRENT (A) and ROTO (RPM)
- Total: 26 features + Class label

References
----------
- DUDU-BLDC preprocessing notebook:
  ``DUDU-BLDC/Scripts/ProcessingScripts/preprocessing.ipynb`` (cells 7–13)
- Voltage-to-physical conversions:
  ``DUDU-BLDC/Data/IntermediateData/readme.md``
"""

from __future__ import annotations

import os
import warnings
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.stats import skew, kurtosis
from scipy.fft import fft

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

#: Sampling rate for Marek's DASYLab recordings (Delta = 5E-05 s).
FS = 20_000

#: Number of header lines to skip in each DASYLab CSV file.
HEADER_LINES = 7

#: Window length in seconds — same as DUDU-BLDC.
WINDOW_SIZE = 0.8

#: Initial transient to discard (seconds) — same as DUDU-BLDC.
CUTOFF = 2.0

#: Number of samples per 0.8-second window.
POINTS_PER_WINDOW = int(WINDOW_SIZE * FS)  # 16 000

#: Threshold voltage for detecting rising edges in the digital pulse signal.
EDGE_THRESHOLD = 2.5

#: A window is treated as start-up transient (and discarded) when its mean RPM
#: falls below this fraction of the recording's own steady-state speed.  The
#: steady-state reference is the 75th percentile of the per-window mean RPM,
#: which is robust to recordings where a large share of windows are transient.
#: The fixed 2.0 s cutoff alone is not sufficient: a few recordings are still
#: accelerating past it, and the surviving transient windows are concentrated
#: in a single class, which makes them a class-correlated artefact.
STARTUP_RPM_FRACTION = 0.9

#: Mapping from motor-name prefix to electrical-condition label.
MOTOR_CLASS = {
    "NOWY": "Healthy",
    "NOWY2": "Healthy",
    "F1": "Elec_Damage",
    "F3": "Elec_Damage",
    "F8": "Elec_Damage",
}

#: Column order — must match ``data/raw/motors.csv`` exactly.
FEATURE_COLUMNS = [
    "CURRENT (A) mean",
    "CURRENT (A) std",
    "CURRENT (A) max",
    "CURRENT (A) rms",
    "CURRENT (A) peak_to_peak",
    "CURRENT (A) skew",
    "CURRENT (A) kurtosis",
    "CURRENT (A) crest_factor",
    "ROTO (RPM) mean",
    "ROTO (RPM) std",
    "ROTO (RPM) max",
    "ROTO (RPM) rms",
    "ROTO (RPM) peak_to_peak",
    "ROTO (RPM) skew",
    "ROTO (RPM) kurtosis",
    "ROTO (RPM) crest_factor",
    "CURRENT (A) Frequency Center",
    "CURRENT (A) Spectrum Area",
    "CURRENT (A) Amp @ 1x RPM",
    "CURRENT (A) Amp @ 2x RPM",
    "CURRENT (A) Amp @ 3x RPM",
    "ROTO (RPM) Frequency Center",
    "ROTO (RPM) Spectrum Area",
    "ROTO (RPM) Amp @ 1x RPM",
    "ROTO (RPM) Amp @ 2x RPM",
    "ROTO (RPM) Amp @ 3x RPM",
    "Class",
]

#: Provenance columns appended *after* ``Class`` so that the first 27 columns
#: remain byte-for-byte compatible with the published DUDU-BLDC ``motors.csv``
#: layout.  They identify which physical motor and which recording each window
#: came from, which is what makes grouped cross-validation possible at all —
#: v1 discarded this information irrecoverably.
META_COLUMNS = [
    "recording_id",
    "motor_id",
    "condition",
    "window_index",
]

EXPECTED_RAW_FILES = 50
EXPECTED_RECORDINGS = 50
EXPECTED_MOTORS = 5
EXPECTED_ROWS = 400
EXPECTED_WINDOWS_PER_RECORDING = 8
EXPECTED_CLASS_COUNTS = {
    "Healthy": 80,
    "Mech_Damage": 80,
    "Elec_Damage": 120,
    "Mech_Elec_Damage": 120,
}


# ---------------------------------------------------------------------------
# Signal conversions
# ---------------------------------------------------------------------------

def voltage_to_current(voltage: np.ndarray) -> np.ndarray:
    """Convert current-sensor voltage to amperes.

    Calibration (from DUDU-BLDC metadata):
        2.5 V → 0 A, 5.0 V → 20 A
        A = (V − 2.5) × 20 / 2.5
    """
    return (voltage - 2.5) * 20.0 / 2.5


def omega_digital_to_rpm(omega_voltage: np.ndarray, time: np.ndarray) -> np.ndarray:
    """Convert a digital pulse speed signal to continuous RPM.

    The ``omega_digital`` channel is a square wave (0–5 V) whose frequency
    is proportional to the rotational speed.  From empirical calibration
    (edge frequency 360 Hz ≈ 21 600 RPM) the conversion is:

        RPM = edge_frequency × 60   (i.e. 1 pulse per revolution)

    Steps
    -----
    1. Detect rising-edge crossings of *EDGE_THRESHOLD*.
    2. Compute instantaneous RPM from the reciprocal of inter-edge periods.
    3. Linearly interpolate the instantaneous RPM to the original uniform
       time grid so the output has the same length as the input.
    """
    # 1. Detect rising edges
    above = omega_voltage >= EDGE_THRESHOLD
    rising = np.where(~above[:-1] & above[1:])[0] + 1  # indices of crossings

    if len(rising) < 2:
        # Fallback: motor not running or signal is flat.
        return np.zeros_like(time)

    # 2. Instantaneous RPM at each mid-point between consecutive edges
    edge_times = time[rising]
    periods = np.diff(edge_times)
    # Guard against zero periods (two edges in the same sample)
    periods = np.where(periods > 0, periods, np.nan)
    inst_rpm = 60.0 / periods  # RPM = 60 / T

    # Place each instantaneous RPM at the midpoint between the two edges
    mid_times = (edge_times[:-1] + edge_times[1:]) / 2.0

    # Remove NaN entries
    valid = ~np.isnan(inst_rpm)
    mid_times = mid_times[valid]
    inst_rpm = inst_rpm[valid]

    if len(inst_rpm) < 2:
        return np.full_like(time, dtype=float, fill_value=0.0)

    # 3. Interpolate to the full time grid
    rpm_interp = np.interp(time, mid_times, inst_rpm)
    return rpm_interp


# ---------------------------------------------------------------------------
# Feature extraction  (matching DUDU-BLDC notebook cell 10 exactly)
# ---------------------------------------------------------------------------

def _crest_factor(x: np.ndarray) -> float:
    """Crest factor as defined in the DUDU-BLDC notebook: max / mean."""
    m = np.mean(x)
    if m == 0:
        return 0.0
    return float(np.max(x) / m)


def _rms(x: np.ndarray) -> float:
    return float(np.sqrt(np.mean(x ** 2)))


def _peak_to_peak(x: np.ndarray) -> float:
    return float(np.ptp(x))


def _amplitude_spectrum(signal_data: np.ndarray, fs: int):
    """One-sided amplitude spectrum (matching DUDU-BLDC notebook)."""
    N = len(signal_data)
    freq_axis = np.fft.fftfreq(N, 1.0 / fs)[: N // 2]
    spectrum = np.abs(fft(signal_data))[: N // 2]
    return freq_axis, spectrum


def _frequency_domain_features(signal_data: np.ndarray, fs: int) -> dict:
    """Frequency-domain features — replicates DUDU-BLDC notebook logic.

    Note: the notebook uses ``signal_data.mean()`` as the "rotation speed"
    for the harmonic lookup, even for the current signal.  We reproduce
    this behaviour exactly for compatibility.
    """
    freq_axis, spectrum = _amplitude_spectrum(signal_data, fs)
    features: dict[str, float] = {}

    total = np.sum(spectrum)
    if total == 0:
        return features

    features["Frequency Center"] = float(np.sum(freq_axis * spectrum) / total)
    features["Spectrum Area"] = float(total)

    rotation_speed = float(signal_data.mean())
    features["Amp @ 1x RPM"] = float(
        spectrum[np.argmin(np.abs(freq_axis - rotation_speed))]
    )
    features["Amp @ 2x RPM"] = float(
        spectrum[np.argmin(np.abs(freq_axis - 2 * rotation_speed))]
    )
    features["Amp @ 3x RPM"] = float(
        spectrum[np.argmin(np.abs(freq_axis - 3 * rotation_speed))]
    )
    return features


def compute_window_features(
    current_a: np.ndarray, roto_rpm: np.ndarray, fs: int
) -> dict[str, float]:
    """Compute all 26 numeric features for one 0.8-second window."""
    features: dict[str, float] = {}

    for name, signal in [("CURRENT (A)", current_a), ("ROTO (RPM)", roto_rpm)]:
        # Time-domain
        features[f"{name} mean"] = float(np.mean(signal))
        features[f"{name} std"] = float(np.std(signal, ddof=0))
        features[f"{name} max"] = float(np.max(signal))
        features[f"{name} rms"] = _rms(signal)
        features[f"{name} peak_to_peak"] = _peak_to_peak(signal)
        skew_val = float(skew(signal, bias=True))
        features[f"{name} skew"] = 0.0 if np.isnan(skew_val) else skew_val
        kurt_val = float(kurtosis(signal, bias=True, fisher=True))
        features[f"{name} kurtosis"] = 0.0 if np.isnan(kurt_val) else kurt_val
        features[f"{name} crest_factor"] = _crest_factor(signal)

        # Frequency-domain
        freq_feats = _frequency_domain_features(signal, fs)
        for key, value in freq_feats.items():
            features[f"{name} {key}"] = value

    return features


# ---------------------------------------------------------------------------
# File I/O
# ---------------------------------------------------------------------------

def parse_dasylab_csv(
    filepath: str | Path,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Parse the three channels required from one DASYLab recording.

    Parameters
    ----------
    filepath : path-like
        Raw DASYLab CSV file. Numeric fields use a decimal comma and
        semicolon delimiter.

    Returns
    -------
    time_s : numpy.ndarray
        Measurement time in seconds, shape ``(n_samples,)``.
    omega_voltage : numpy.ndarray
        Digital speed-pulse voltage in volts, shape ``(n_samples,)``.
    current_voltage : numpy.ndarray
        Current-sensor voltage in volts, shape ``(n_samples,)``.

    Raises
    ------
    ValueError
        If a non-empty data row has fewer than six fields, contains a value
        that cannot be parsed after decimal-comma conversion, or if the time
        samples are not strictly increasing.
    """
    filepath = Path(filepath)
    times = []
    omega = []
    curr1 = []

    with filepath.open(encoding="utf-8") as f:
        # Skip 7 header lines
        for _ in range(HEADER_LINES):
            next(f)

        for line_number, line in enumerate(f, start=HEADER_LINES + 1):
            line = line.strip().rstrip(";")
            if not line:
                continue
            parts = line.split(";")
            if len(parts) < 6:
                raise ValueError(
                    f"{filepath}: line {line_number} has {len(parts)} fields; "
                    "at least 6 are required."
                )
            values = [part.replace(",", ".") for part in parts]
            try:
                times.append(float(values[0]))
                omega.append(float(values[1]))
                curr1.append(float(values[5]))
            except ValueError as exc:
                raise ValueError(
                    f"{filepath}: line {line_number} contains an invalid "
                    "decimal-comma numeric value."
                ) from exc

    time_s = np.asarray(times, dtype=float)
    omega_voltage = np.asarray(omega, dtype=float)
    current_voltage = np.asarray(curr1, dtype=float)
    if time_s.size == 0:
        raise ValueError(f"{filepath}: no data rows were parsed.")
    if not np.all(np.diff(time_s) > 0):
        raise ValueError(f"{filepath}: measurement time must be strictly increasing.")
    return time_s, omega_voltage, current_voltage


def classify_file(filename: str) -> tuple[str, str, str, str]:
    """Determine class and provenance from the file name.

    Naming convention: ``{MOTOR}-{condition}-{repeat}.CSV``
    where condition is ``beztrytytki`` (no cable tie → no mech. damage)
    or ``trytytka`` (cable tie → mechanical damage).

    Returns
    -------
    (fault_class, recording_id, motor_id, condition)
    """
    base = os.path.splitext(filename)[0]
    parts = base.split("-")
    if len(parts) < 2:
        raise ValueError(f"Unexpected file name layout: {filename!r}")
    motor_prefix = parts[0]          # e.g. "F1", "NOWY", "NOWY2"
    condition = parts[1]             # "beztrytytki" or "trytytka"

    elec_class = MOTOR_CLASS.get(motor_prefix)
    if elec_class is None:
        raise ValueError(f"Unknown motor prefix: {motor_prefix!r} in {filename}")
    if condition not in ("beztrytytki", "trytytka"):
        raise ValueError(f"Unknown condition {condition!r} in {filename}")

    has_mech_damage = condition == "trytytka"

    if elec_class == "Healthy" and not has_mech_damage:
        fault_class = "Healthy"
    elif elec_class == "Healthy" and has_mech_damage:
        fault_class = "Mech_Damage"
    elif elec_class == "Elec_Damage" and not has_mech_damage:
        fault_class = "Elec_Damage"
    else:
        fault_class = "Mech_Elec_Damage"

    return fault_class, base, motor_prefix, condition


# ---------------------------------------------------------------------------
# Main pipeline
# ---------------------------------------------------------------------------

def process_file(filepath: str | Path) -> list[dict[str, float | str]]:
    """Process a single raw CSV file and return a list of feature dicts.

    Each dict represents one 0.8-second window extracted from the recording.
    """
    filepath = Path(filepath)
    filename = filepath.name
    fault_class, recording_id, motor_id, condition = classify_file(filename)

    print(f"  {filename:40s}  class={fault_class:20s}", end="", flush=True)

    time_s, omega_v, curr1_v = parse_dasylab_csv(filepath)

    # Convert to physical units
    current_a = voltage_to_current(curr1_v)
    roto_rpm = omega_digital_to_rpm(omega_v, time_s)

    # Discard initial transient
    cutoff_idx = np.searchsorted(time_s, CUTOFF)
    if len(time_s) - cutoff_idx < POINTS_PER_WINDOW:
        raise ValueError(
            f"{filepath}: fewer than one complete {WINDOW_SIZE:.1f} s window "
            f"remains after the {CUTOFF:.1f} s cutoff."
        )
    current_a = current_a[cutoff_idx:]
    roto_rpm = roto_rpm[cutoff_idx:]
    time_s = time_s[cutoff_idx:]

    # Reset time to zero
    time_s = time_s - time_s[0]

    # Divide into 0.8-second windows
    n_windows = len(current_a) // POINTS_PER_WINDOW
    rows: list[dict] = []

    for w in range(n_windows):
        start = w * POINTS_PER_WINDOW
        end = start + POINTS_PER_WINDOW

        feats = compute_window_features(
            current_a[start:end], roto_rpm[start:end], FS
        )
        feats["Class"] = fault_class
        feats["recording_id"] = recording_id
        feats["motor_id"] = motor_id
        feats["condition"] = condition
        feats["window_index"] = w
        rows.append(feats)

    print(f"  -> {n_windows} windows")
    return rows


def drop_startup_windows(rows: list[dict]) -> tuple[list[dict], list[dict]]:
    """Discard windows still inside the start-up transient.

    The fixed ``CUTOFF`` is applied per-recording in the time domain, but a few
    recordings are still spinning up past 2.0 s.  Those windows are rejected
    here against a *per-recording* steady-state reference so that recordings
    with genuinely different nominal speeds are not penalised.
    """
    by_recording: dict[str, list[dict]] = {}
    for row in rows:
        by_recording.setdefault(row["recording_id"], []).append(row)

    kept: list[dict] = []
    dropped: list[dict] = []
    for recording_id, recording_rows in by_recording.items():
        speeds = np.array([r["ROTO (RPM) mean"] for r in recording_rows])
        reference = float(np.percentile(speeds, 75))
        threshold = STARTUP_RPM_FRACTION * reference
        for row in recording_rows:
            if row["ROTO (RPM) mean"] < threshold:
                dropped.append(row)
            else:
                kept.append(row)
    return kept, dropped


def equalize_windows_per_recording(rows: list[dict]) -> tuple[list[dict], int]:
    """Trim every recording to the same number of windows.

    Recording lengths vary between ~9 s and ~14 s, so without trimming a single
    long recording would contribute up to 15 windows while others contribute 8,
    silently over-weighting it in both training and stratification.
    """
    by_recording: dict[str, list[dict]] = {}
    for row in rows:
        by_recording.setdefault(row["recording_id"], []).append(row)

    n_keep = min(len(v) for v in by_recording.values())

    kept: list[dict] = []
    for recording_id in sorted(by_recording):
        recording_rows = sorted(by_recording[recording_id], key=lambda r: r["window_index"])
        kept.extend(recording_rows[:n_keep])
    return kept, n_keep


def validate_dataset_expectations(
    rows: list[dict],
    *,
    raw_file_count: int,
) -> None:
    """Enforce the declared DUDU-BLDC 1.5 release invariants.

    Parameters
    ----------
    rows : list of dict
        Processed window records after transient rejection and equalisation.
    raw_file_count : int
        Number of source DASYLab recordings discovered before processing.

    Raises
    ------
    ValueError
        If the number of raw files, recordings, motors, processed rows,
        windows per recording, or class counts differs from the measurement
        campaign specification.
    """
    recording_counts = Counter(str(row["recording_id"]) for row in rows)
    motor_ids = {str(row["motor_id"]) for row in rows}
    class_counts = Counter(str(row["Class"]) for row in rows)

    failures: list[str] = []
    if raw_file_count != EXPECTED_RAW_FILES:
        failures.append(
            f"raw files: expected {EXPECTED_RAW_FILES}, found {raw_file_count}"
        )
    if len(recording_counts) != EXPECTED_RECORDINGS:
        failures.append(
            f"recordings: expected {EXPECTED_RECORDINGS}, found {len(recording_counts)}"
        )
    if len(motor_ids) != EXPECTED_MOTORS:
        failures.append(f"motors: expected {EXPECTED_MOTORS}, found {len(motor_ids)}")
    if len(rows) != EXPECTED_ROWS:
        failures.append(f"rows: expected {EXPECTED_ROWS}, found {len(rows)}")

    invalid_recordings = {
        recording_id: count
        for recording_id, count in sorted(recording_counts.items())
        if count != EXPECTED_WINDOWS_PER_RECORDING
    }
    if invalid_recordings:
        failures.append(
            "windows per recording: expected "
            f"{EXPECTED_WINDOWS_PER_RECORDING}; mismatches={invalid_recordings}"
        )
    if dict(class_counts) != EXPECTED_CLASS_COUNTS:
        failures.append(
            f"class counts: expected {EXPECTED_CLASS_COUNTS}, "
            f"found {dict(sorted(class_counts.items()))}"
        )

    if failures:
        raise ValueError(
            "DUDU-BLDC 1.5 preprocessing validation failed:\n- "
            + "\n- ".join(failures)
        )


def main() -> None:
    # Suppress scipy precision-loss warnings for nearly-constant signal windows
    warnings.filterwarnings("ignore", message="Precision loss", category=RuntimeWarning)
    # Resolve paths relative to the repository root
    script_dir = Path(__file__).resolve().parent
    repo_root = script_dir.parent.parent
    input_dir = repo_root / "data" / "input"
    output_dir = repo_root / "data" / "analysis"
    output_file = output_dir / "motors_dudu_bldc_1_5.csv"

    csv_files = sorted(input_dir.glob("*.CSV"), key=lambda path: path.name)
    if len(csv_files) != EXPECTED_RAW_FILES:
        raise ValueError(
            f"DUDU-BLDC 1.5 preprocessing validation failed: raw files: "
            f"expected {EXPECTED_RAW_FILES}, found {len(csv_files)} in {input_dir}"
        )

    print(f"Found {len(csv_files)} CSV files in {input_dir}")
    print(f"Sampling rate: {FS} Hz, window: {WINDOW_SIZE} s "
          f"({POINTS_PER_WINDOW} pts), cutoff: {CUTOFF} s\n")

    all_rows: list[dict] = []
    for filepath in csv_files:
        rows = process_file(filepath)
        all_rows.extend(rows)

    print(f"\nTotal windows extracted: {len(all_rows)}")

    # Reject residual start-up transient, then equalise recording weight.
    all_rows, dropped = drop_startup_windows(all_rows)
    print(f"Start-up windows rejected: {len(dropped)} "
          f"(< {STARTUP_RPM_FRACTION:.0%} of the recording's 75th-pct speed)")
    for row in sorted(dropped, key=lambda r: (r["recording_id"], r["window_index"])):
        print(f"    {row['recording_id']:24s} window {row['window_index']:2d}  "
              f"class={row['Class']:18s} RPM={row['ROTO (RPM) mean']:8.0f}")

    all_rows, n_keep = equalize_windows_per_recording(all_rows)
    print(f"Windows kept per recording: {n_keep}")
    print(f"Total windows retained: {len(all_rows)}")

    validate_dataset_expectations(all_rows, raw_file_count=len(csv_files))
    if n_keep != EXPECTED_WINDOWS_PER_RECORDING:
        raise ValueError(
            "DUDU-BLDC 1.5 preprocessing validation failed: windows kept per "
            f"recording: expected {EXPECTED_WINDOWS_PER_RECORDING}, found {n_keep}"
        )

    columns = FEATURE_COLUMNS + META_COLUMNS

    # Write output CSV
    output_dir.mkdir(parents=True, exist_ok=True)
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        # Write header with leading comma (index column) like motors.csv
        f.write("," + ",".join(columns) + "\n")
        for idx, row in enumerate(all_rows):
            values = [str(row.get(col, "")) for col in columns]
            f.write(f"{idx}," + ",".join(values) + "\n")

    print(f"Output written to: {output_file}")

    # Quick summary
    class_counts: dict[str, int] = {}
    for row in all_rows:
        c = row["Class"]
        class_counts[c] = class_counts.get(c, 0) + 1
    print("\nClass distribution:")
    for cls in sorted(class_counts):
        print(f"  {cls:20s}: {class_counts[cls]:4d} windows")

    motor_counts: dict[str, int] = {}
    for row in all_rows:
        m = row["motor_id"]
        motor_counts[m] = motor_counts.get(m, 0) + 1
    print("\nWindows per motor:")
    for motor in sorted(motor_counts):
        print(f"  {motor:20s}: {motor_counts[motor]:4d} windows")


if __name__ == "__main__":
    main()
