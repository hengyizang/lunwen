"""Inference and evaluation for the PMSM sensor-relocation study.

This script reproduces the preprocessing, model inference, temporal
post-processing, diagnostic metrics, class-wise recall, confusion matrices,
and optional recording-level bootstrap analysis used in the revised study.

Example
-------
Run a single rotational speed::

    python inference_evaluation.py --rpm 500 --data-root ./data --model-dir ./models

Run all released rotational speeds::

    python inference_evaluation.py --rpm all --data-root ./data --model-dir ./models

Expected data layout
--------------------
The script accepts either a root directory containing speed-specific folders::

    data/
      Motor_Data_500rpm/
      Motor_Data_750rpm/
      Motor_Data_1000rpm/

or a single speed-specific directory passed with ``--data-dir``.
Each speed-specific directory is expected to contain::

    LocA_Test_Noise/
    LocB_Test_Noise/
    LocC_Val_Test_Noise/

Each location directory must contain class folders named BF, EF, MF, NR, and SF.

Expected model files
--------------------
By default, model checkpoints are resolved as::

    models/best_500rpm_Train.pth
    models/best_750rpm_Train.pth
    models/best_1000rpm_Train.pth

Model output-index conventions are handled automatically:

    500 rpm:  0=EF, 1=BF, 2=MF, 3=NR, 4=SF
    750 rpm:  0=BF, 1=EF, 2=MF, 3=NR, 4=SF
    1000 rpm: 0=BF, 1=EF, 2=MF, 3=NR, 4=SF

A specific checkpoint can be supplied with ``--model-path`` when running a
single speed.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
from typing import Dict, Iterable, List, Sequence, Tuple

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from scipy.fftpack import fft
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, recall_score
from torch.utils.data import DataLoader, Dataset


SUPPORTED_RPMS = (500, 750, 1000)
NUM_CLASSES = 5
NORMAL_IDX = 3
DISPLAY_CLASS_NAMES = ["NR", "BF", "MF", "SF", "EF"]

# The 500 rpm checkpoint was trained with a different output-index order
# from the 750 and 1000 rpm checkpoints. These mappings reproduce the
# class-index conventions used by the original speed-specific inference code.
MODEL_CLASS_ORDER = {
    500: ["EF", "BF", "MF", "NR", "SF"],
    750: ["BF", "EF", "MF", "NR", "SF"],
    1000: ["BF", "EF", "MF", "NR", "SF"],
}

# Legacy folder names are accepted for compatibility with the original
# 500 rpm dataset organization. Released datasets may use the canonical
# folder names BF, EF, MF, NR, and SF.
CLASS_NAME_ALIASES = {
    "BF": "BF",
    "EF": "EF",
    "MF": "MF",
    "NR": "NR",
    "SF": "SF",
    "bf": "BF",
    "0.5mmf": "EF",
    "mf": "MF",
    "normal": "NR",
    "saf": "SF",
}

# Signal segmentation and inference settings used in the study.
SEGMENT_LENGTH = 1000
SEGMENT_STRIDE = 100
DEFAULT_TEMPORAL_WINDOW = 20
DEFAULT_TEMPORAL_STEP = 1
DEFAULT_BATCH_SIZE = 64
DEFAULT_BOOTSTRAP_RESAMPLES = 1000
DEFAULT_BOOTSTRAP_SEED = 42

LOCATION_FOLDERS = {
    "Loc A": "LocA_Test_Noise",
    "Loc B": "LocB_Test_Noise",
    "Loc C": "LocC_Val_Test_Noise",
}

BOOT_METRICS = ("Acc", "F1", "FAR", "MAR")
BOOT_STRATEGIES = ("Raw", "TMV", "TMA", "TMP")
BOOT_PAIRS = (
    ("TMP", "Raw"),
    ("TMA", "Raw"),
    ("TMV", "Raw"),
    ("TMP", "TMA"),
)


def get_class_map(rpm: int) -> Dict[str, int]:
    """Return the canonical class-to-output-index mapping for one speed."""
    return {name: index for index, name in enumerate(MODEL_CLASS_ORDER[rpm])}


def get_display_class_order(rpm: int) -> List[int]:
    """Return model-output indices in manuscript display order NR, BF, MF, SF, EF."""
    class_map = get_class_map(rpm)
    return [class_map[name] for name in DISPLAY_CLASS_NAMES]


def canonicalize_class_name(folder_name: str) -> str | None:
    """Map canonical or legacy folder names to BF, EF, MF, NR, or SF."""
    if folder_name in CLASS_NAME_ALIASES:
        return CLASS_NAME_ALIASES[folder_name]
    upper_name = folder_name.upper()
    if upper_name in {"BF", "EF", "MF", "NR", "SF"}:
        return upper_name
    return None


class InferenceDataset(Dataset):
    def __init__(self, data_x: np.ndarray, data_y: np.ndarray):
        self.x = data_x
        self.y = torch.as_tensor(data_y, dtype=torch.long)

    def __len__(self) -> int:
        return len(self.x)

    def __getitem__(self, index: int):
        feature = compute_log_fft(self.x[index].copy())
        return torch.as_tensor(feature, dtype=torch.float32), self.y[index]


class BaselineMulticlassCRNN(nn.Module):
    """1D-CNN-BiLSTM architecture used in the study."""

    def __init__(self):
        super().__init__()

        self.feature_extractor = nn.Sequential(
            nn.Conv1d(3, 32, kernel_size=15, stride=2, padding=7),
            nn.BatchNorm1d(32),
            nn.ReLU(),
            nn.MaxPool1d(2),
            nn.Dropout(0.2),
            nn.Conv1d(32, 64, kernel_size=7, stride=1, padding=3),
            nn.BatchNorm1d(64),
            nn.ReLU(),
            nn.MaxPool1d(2),
            nn.Dropout(0.2),
            nn.Conv1d(64, 128, kernel_size=5, stride=1, padding=2),
            nn.BatchNorm1d(128),
            nn.ReLU(),
            nn.MaxPool1d(2),
            nn.Conv1d(128, 256, kernel_size=3, stride=1, padding=1),
            nn.BatchNorm1d(256),
            nn.ReLU(),
        )

        self.lstm = nn.LSTM(
            input_size=256,
            hidden_size=128,
            num_layers=1,
            batch_first=True,
            bidirectional=True,
        )

        self.class_classifier = nn.Sequential(
            nn.Flatten(),
            nn.Linear(256, 64),
            nn.BatchNorm1d(64),
            nn.ReLU(),
            nn.Dropout(0.4),
            nn.Linear(64, NUM_CLASSES),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        features = self.feature_extractor(x)
        features = features.permute(0, 2, 1)
        lstm_out, _ = self.lstm(features)
        last_output = lstm_out[:, -1, :]
        return self.class_classifier(last_output)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run PMSM fault-diagnosis inference for 500, 750, or 1000 rpm."
    )
    parser.add_argument(
        "--rpm",
        required=True,
        choices=["500", "750", "1000", "all"],
        help="Rotational speed to evaluate, or 'all' to evaluate all released speeds.",
    )
    parser.add_argument(
        "--data-root",
        type=Path,
        default=Path("data"),
        help="Root directory containing Motor_Data_<rpm>rpm folders (default: ./data).",
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=None,
        help="Direct path to one speed-specific data directory. Valid only for a single --rpm.",
    )
    parser.add_argument(
        "--model-dir",
        type=Path,
        default=Path("models"),
        help="Directory containing best_<rpm>rpm_Train.pth checkpoints (default: ./models).",
    )
    parser.add_argument(
        "--model-path",
        type=Path,
        default=None,
        help="Direct path to one checkpoint. Valid only for a single --rpm.",
    )
    parser.add_argument(
        "--window",
        type=int,
        default=DEFAULT_TEMPORAL_WINDOW,
        help=f"Temporal aggregation window size (default: {DEFAULT_TEMPORAL_WINDOW}).",
    )
    parser.add_argument(
        "--step",
        type=int,
        default=DEFAULT_TEMPORAL_STEP,
        help=f"Temporal aggregation step in segments (default: {DEFAULT_TEMPORAL_STEP}).",
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=DEFAULT_BATCH_SIZE,
        help=f"Inference batch size (default: {DEFAULT_BATCH_SIZE}).",
    )
    parser.add_argument(
        "--device",
        choices=["auto", "cpu", "cuda"],
        default="auto",
        help="Inference device (default: auto).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("results"),
        help="Directory for CSV outputs and confusion matrices (default: ./results).",
    )
    parser.add_argument(
        "--bootstrap-resamples",
        type=int,
        default=DEFAULT_BOOTSTRAP_RESAMPLES,
        help=(
            "Number of recording-level bootstrap resamples. "
            "Set to 0 to disable bootstrap analysis "
            f"(default: {DEFAULT_BOOTSTRAP_RESAMPLES})."
        ),
    )
    parser.add_argument(
        "--bootstrap-seed",
        type=int,
        default=DEFAULT_BOOTSTRAP_SEED,
        help=f"Bootstrap random seed (default: {DEFAULT_BOOTSTRAP_SEED}).",
    )
    parser.add_argument(
        "--no-confusion-matrix",
        action="store_true",
        help="Disable confusion-matrix figure generation.",
    )
    parser.add_argument(
        "--disable-rpm-filename-filter",
        action="store_true",
        help=(
            "Do not require CSV filenames to contain the selected '<rpm>rpm' token. "
            "Use this only if each speed is already separated into its own directory."
        ),
    )

    args = parser.parse_args()

    if args.rpm == "all" and args.data_dir is not None:
        parser.error("--data-dir cannot be used with --rpm all. Use --data-root instead.")
    if args.rpm == "all" and args.model_path is not None:
        parser.error("--model-path cannot be used with --rpm all. Use --model-dir instead.")
    if args.window < 1:
        parser.error("--window must be at least 1.")
    if args.step < 1:
        parser.error("--step must be at least 1.")
    if args.bootstrap_resamples < 0:
        parser.error("--bootstrap-resamples cannot be negative.")

    return args


def resolve_device(device_arg: str) -> torch.device:
    if device_arg == "auto":
        return torch.device("cuda" if torch.cuda.is_available() else "cpu")
    if device_arg == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA was requested but is not available.")
    return torch.device(device_arg)


def resolve_data_dir(args: argparse.Namespace, rpm: int) -> Path:
    if args.data_dir is not None:
        return args.data_dir.expanduser().resolve()

    root = args.data_root.expanduser().resolve()
    candidates = [
        root / f"Motor_Data_{rpm}rpm",
        root / f"{rpm}rpm",
        root,
    ]

    for candidate in candidates:
        if all((candidate / folder).is_dir() for folder in LOCATION_FOLDERS.values()):
            return candidate

    expected = root / f"Motor_Data_{rpm}rpm"
    raise FileNotFoundError(
        "Could not locate the speed-specific data directory. "
        f"Expected location folders under: {expected}"
    )


def resolve_model_path(args: argparse.Namespace, rpm: int) -> Path:
    if args.model_path is not None:
        path = args.model_path.expanduser().resolve()
    else:
        path = (args.model_dir.expanduser().resolve() / f"best_{rpm}rpm_Train.pth")

    if not path.is_file():
        raise FileNotFoundError(f"Model checkpoint not found: {path}")
    return path


def compute_log_fft(window: np.ndarray) -> np.ndarray:
    """Apply DC removal, single-sided FFT, log magnitude, and per-axis z-normalization."""
    processed_axes = []

    for axis_index in range(3):
        signal = window[:, axis_index]
        signal = signal - np.mean(signal)

        fft_magnitude = np.abs(fft(signal))[: len(signal) // 2]
        fft_log = 20.0 * np.log10(fft_magnitude + 1e-6)
        fft_normalized = (fft_log - np.mean(fft_log)) / (np.std(fft_log) + 1e-6)
        processed_axes.append(fft_normalized)

    return np.asarray(processed_axes)


def load_recordings_from_path(
    path: Path,
    rpm: int,
    filter_filenames_by_rpm: bool,
) -> List[Dict[str, object]]:
    """Load CSV files while preserving recording boundaries."""
    recordings: List[Dict[str, object]] = []

    if not path.is_dir():
        print(f"Location folder not found: {path}")
        return recordings

    rpm_token = f"{rpm}rpm".lower()

    for label_name in sorted(os.listdir(path)):
        target_dir = path / label_name
        if not target_dir.is_dir():
            continue
        canonical_label = canonicalize_class_name(label_name)
        if canonical_label is None:
            print(f"Skipping unknown class folder: {label_name}")
            continue

        class_map = get_class_map(rpm)
        label_code = class_map[canonical_label]

        for file_name in sorted(os.listdir(target_dir)):
            if not file_name.lower().endswith(".csv"):
                continue
            if filter_filenames_by_rpm and rpm_token not in file_name.lower():
                continue

            file_path = target_dir / file_name

            try:
                dataframe = pd.read_csv(file_path).dropna()

                if {"ax", "ay", "az"}.issubset(dataframe.columns):
                    values = dataframe[["ax", "ay", "az"]].to_numpy()
                else:
                    values = dataframe.iloc[:, :3].to_numpy()

                if len(values) < SEGMENT_LENGTH:
                    print(f"Skipping short recording: {file_path}")
                    continue

                segments = []
                labels = []

                # This range intentionally matches the original inference code.
                for start in range(0, len(values) - SEGMENT_LENGTH, SEGMENT_STRIDE):
                    segments.append(values[start : start + SEGMENT_LENGTH])
                    labels.append(label_code)

                if segments:
                    recordings.append(
                        {
                            "x": np.asarray(segments),
                            "y": np.asarray(labels),
                            "file": file_name,
                            "label": label_name,
                        }
                    )
            except Exception as exc:
                print(f"Failed to load {file_path}: {exc}")

    return recordings


def load_model(model_path: Path, device: torch.device) -> nn.Module:
    model = BaselineMulticlassCRNN().to(device)

    try:
        checkpoint = torch.load(model_path, map_location=device, weights_only=True)
    except TypeError:
        checkpoint = torch.load(model_path, map_location=device)

    if isinstance(checkpoint, dict) and "state_dict" in checkpoint:
        state_dict = checkpoint["state_dict"]
    else:
        state_dict = checkpoint

    model.load_state_dict(state_dict)
    model.eval()
    return model


def calc_metrics(trues: Sequence[int], preds: Sequence[int]) -> Dict[str, float]:
    trues_array = np.asarray(trues)
    preds_array = np.asarray(preds)

    accuracy = accuracy_score(trues_array, preds_array) * 100.0
    macro_f1 = f1_score(
        trues_array,
        preds_array,
        average="macro",
        zero_division=0,
    ) * 100.0

    true_normal = trues_array == NORMAL_IDX
    true_fault = trues_array != NORMAL_IDX
    pred_normal = preds_array == NORMAL_IDX
    pred_fault = preds_array != NORMAL_IDX

    false_positive = np.sum(true_normal & pred_fault)
    true_negative = np.sum(true_normal & pred_normal)
    true_positive = np.sum(true_fault & pred_fault)
    false_negative = np.sum(true_fault & pred_normal)

    far_denominator = true_negative + false_positive
    mar_denominator = true_positive + false_negative

    far = 100.0 * false_positive / far_denominator if far_denominator > 0 else 0.0
    mar = 100.0 * false_negative / mar_denominator if mar_denominator > 0 else 0.0
    sensitivity = (
        100.0 * true_positive / mar_denominator if mar_denominator > 0 else 0.0
    )

    return {
        "Acc": float(accuracy),
        "F1": float(macro_f1),
        "FAR": float(far),
        "MAR": float(mar),
        "Sensitivity": float(sensitivity),
    }


def calc_classwise_recall(
    trues: Sequence[int],
    preds: Sequence[int],
    display_class_order: Sequence[int],
) -> Dict[str, float]:
    recalls = recall_score(
        np.asarray(trues),
        np.asarray(preds),
        labels=list(display_class_order),
        average=None,
        zero_division=0,
    ) * 100.0

    return {
        class_name: float(recall_value)
        for class_name, recall_value in zip(DISPLAY_CLASS_NAMES, recalls)
    }


def temporal_predictions(
    probabilities: np.ndarray,
    raw_predictions: np.ndarray,
    true_label: int,
    window: int,
    step: int,
) -> Tuple[List[int], List[int], List[int], List[int]]:
    """Compute TMV, TMA, and TMP predictions within one recording."""
    tmv_predictions: List[int] = []
    tma_predictions: List[int] = []
    tmp_predictions: List[int] = []
    temporal_trues: List[int] = []

    if len(probabilities) < window:
        return tmv_predictions, tma_predictions, tmp_predictions, temporal_trues

    for start in range(0, len(probabilities) - window + 1, step):
        probability_chunk = probabilities[start : start + window]
        raw_chunk = raw_predictions[start : start + window]

        tmp_prediction = int(np.argmax(np.max(probability_chunk, axis=0)))
        tmv_prediction = int(np.bincount(raw_chunk, minlength=NUM_CLASSES).argmax())
        tma_prediction = int(np.argmax(np.mean(probability_chunk, axis=0)))

        tmp_predictions.append(tmp_prediction)
        tmv_predictions.append(tmv_prediction)
        tma_predictions.append(tma_prediction)
        temporal_trues.append(true_label)

    return tmv_predictions, tma_predictions, tmp_predictions, temporal_trues


def save_confusion_matrix(
    trues: Sequence[int],
    preds: Sequence[int],
    title: str,
    output_path: Path,
    display_class_order: Sequence[int],
) -> None:
    cm = confusion_matrix(
        np.asarray(trues),
        np.asarray(preds),
        labels=list(display_class_order),
    )

    row_sum = cm.sum(axis=1, keepdims=True)
    cm_percent = np.divide(
        cm,
        row_sum,
        out=np.zeros_like(cm, dtype=float),
        where=row_sum != 0,
    ) * 100.0

    fig, ax = plt.subplots(figsize=(4.5, 4.0))
    image = ax.imshow(
        cm_percent,
        cmap="Blues",
        vmin=0,
        vmax=100,
        interpolation="nearest",
        aspect="equal",
    )

    colorbar = fig.colorbar(image, ax=ax, fraction=0.046, pad=0.04)
    colorbar.set_ticks([0, 25, 50, 75, 100])
    colorbar.set_label("Row-normalized (%)", fontsize=10)
    colorbar.ax.tick_params(labelsize=9)

    ax.set_xticks(np.arange(len(DISPLAY_CLASS_NAMES)))
    ax.set_yticks(np.arange(len(DISPLAY_CLASS_NAMES)))
    ax.set_xticklabels(DISPLAY_CLASS_NAMES, fontsize=10)
    ax.set_yticklabels(DISPLAY_CLASS_NAMES, fontsize=10)
    plt.setp(
        ax.get_xticklabels(),
        rotation=45,
        ha="right",
        rotation_mode="anchor",
    )

    ax.set_xlabel("Predicted label", fontsize=11)
    ax.set_ylabel("True label", fontsize=11)
    ax.set_title(title, fontsize=12, fontweight="bold", pad=8)

    for row in range(cm.shape[0]):
        for column in range(cm.shape[1]):
            text_color = "white" if cm_percent[row, column] >= 50 else "dimgray"
            ax.text(
                column,
                row,
                str(cm[row, column]),
                ha="center",
                va="center",
                fontsize=9,
                color=text_color,
            )

    ax.tick_params(axis="both", which="both", length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)

    fig.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path.with_suffix(".pdf"), bbox_inches="tight")
    fig.savefig(output_path.with_suffix(".png"), dpi=600, bbox_inches="tight")
    plt.close(fig)


def bootstrap_pick(
    predictions_per_recording: Sequence[np.ndarray],
    labels: Sequence[int],
    indices: Sequence[int],
) -> Tuple[np.ndarray, np.ndarray]:
    predictions = np.concatenate([predictions_per_recording[index] for index in indices])
    trues = np.concatenate(
        [
            np.full(
                len(predictions_per_recording[index]),
                labels[index],
                dtype=np.int64,
            )
            for index in indices
        ]
    )
    return trues, predictions


def stratified_bootstrap_indices(
    rng: np.random.Generator,
    labels: Sequence[int],
) -> np.ndarray:
    labels_array = np.asarray(labels)
    sampled_indices = []

    for class_index in np.unique(labels_array):
        pool = np.where(labels_array == class_index)[0]
        sampled_indices.append(rng.choice(pool, size=len(pool), replace=True))

    return np.concatenate(sampled_indices)


def ci95(values: Iterable[float]) -> Tuple[float, float]:
    array = np.asarray(list(values), dtype=float)
    array = array[~np.isnan(array)]
    if array.size == 0:
        return np.nan, np.nan
    return float(np.percentile(array, 2.5)), float(np.percentile(array, 97.5))


def run_recording_bootstrap(
    rpm: int,
    location: str,
    bootstrap_records: Sequence[Dict[str, object]],
    raw_predictions: np.ndarray,
    tmv_predictions: np.ndarray,
    tma_predictions: np.ndarray,
    tmp_predictions: np.ndarray,
    n_resamples: int,
    seed: int,
) -> Tuple[List[Dict[str, object]], List[Dict[str, object]]]:
    """Estimate recording-level marginal and paired bootstrap confidence intervals."""
    labels = [int(record["label_code"]) for record in bootstrap_records]
    raw_slices = [record["raw_slice"] for record in bootstrap_records]
    window_slices = [record["window_slice"] for record in bootstrap_records]

    per_recording = {
        "Raw": [raw_predictions[start:end] for start, end in raw_slices],
        "TMV": [tmv_predictions[start:end] for start, end in window_slices],
        "TMA": [tma_predictions[start:end] for start, end in window_slices],
        "TMP": [tmp_predictions[start:end] for start, end in window_slices],
    }

    all_indices = np.arange(len(labels))
    point_estimates: Dict[str, Dict[str, float]] = {}

    for strategy in BOOT_STRATEGIES:
        trues, preds = bootstrap_pick(per_recording[strategy], labels, all_indices)
        metrics = calc_metrics(trues, preds)
        point_estimates[strategy] = {metric: metrics[metric] for metric in BOOT_METRICS}

    bootstrap_values = {
        strategy: {metric: np.empty(n_resamples) for metric in BOOT_METRICS}
        for strategy in BOOT_STRATEGIES
    }
    paired_differences = {
        pair: {metric: np.empty(n_resamples) for metric in BOOT_METRICS}
        for pair in BOOT_PAIRS
    }

    rng = np.random.default_rng(seed)

    for resample_index in range(n_resamples):
        sampled_indices = stratified_bootstrap_indices(rng, labels)
        sampled_metrics: Dict[str, Dict[str, float]] = {}

        for strategy in BOOT_STRATEGIES:
            trues, preds = bootstrap_pick(
                per_recording[strategy],
                labels,
                sampled_indices,
            )
            metrics = calc_metrics(trues, preds)
            sampled_metrics[strategy] = {metric: metrics[metric] for metric in BOOT_METRICS}

            for metric in BOOT_METRICS:
                bootstrap_values[strategy][metric][resample_index] = metrics[metric]

        for first, second in BOOT_PAIRS:
            for metric in BOOT_METRICS:
                paired_differences[(first, second)][metric][resample_index] = (
                    sampled_metrics[first][metric] - sampled_metrics[second][metric]
                )

    metric_rows: List[Dict[str, object]] = []
    difference_rows: List[Dict[str, object]] = []

    print("\n" + "=" * 110)
    print(
        f"RECORDING-LEVEL BOOTSTRAP | {rpm} rpm | {location} | "
        f"{len(labels)} recordings | {n_resamples} resamples"
    )
    print("=" * 110)
    print(f"{'Strategy':<10s}" + "".join(f"{metric:>25s}" for metric in BOOT_METRICS))

    for strategy in BOOT_STRATEGIES:
        line = f"{strategy:<10s}"
        for metric in BOOT_METRICS:
            low, high = ci95(bootstrap_values[strategy][metric])
            point = point_estimates[strategy][metric]
            line += f"{point:>8.2f} [{low:6.2f},{high:6.2f}]"
            metric_rows.append(
                {
                    "rpm": rpm,
                    "location": location,
                    "strategy": strategy,
                    "metric": metric,
                    "point": point,
                    "ci_low": low,
                    "ci_high": high,
                }
            )
        print(line)

    print("-" * 110)
    print("Paired differences computed within the same bootstrap resample")

    for first, second in BOOT_PAIRS:
        line = f"{first}-{second:<6s}"
        for metric in BOOT_METRICS:
            low, high = ci95(paired_differences[(first, second)][metric])
            point_difference = point_estimates[first][metric] - point_estimates[second][metric]
            excludes_zero = bool(low > 0 or high < 0)
            line += f"{point_difference:>8.2f} [{low:6.2f},{high:6.2f}]"
            line += "*" if excludes_zero else " "
            difference_rows.append(
                {
                    "rpm": rpm,
                    "location": location,
                    "comparison": f"{first} - {second}",
                    "metric": metric,
                    "point_difference": point_difference,
                    "ci_low": low,
                    "ci_high": high,
                    "excludes_zero": excludes_zero,
                }
            )
        print(line)

    print("* 95% confidence interval excludes zero")
    print("=" * 110)

    return metric_rows, difference_rows


def infer_recording(
    model: nn.Module,
    recording: Dict[str, object],
    batch_size: int,
    device: torch.device,
) -> Tuple[np.ndarray, np.ndarray]:
    loader = DataLoader(
        InferenceDataset(recording["x"], recording["y"]),
        batch_size=batch_size,
        shuffle=False,
    )

    probabilities = []
    trues = []

    with torch.no_grad():
        for features, labels in loader:
            logits = model(features.to(device))
            batch_probabilities = torch.softmax(logits, dim=1)
            probabilities.extend(batch_probabilities.cpu().numpy())
            trues.extend(labels.numpy())

    return np.asarray(probabilities), np.asarray(trues)


def print_metrics(strategy: str, metrics: Dict[str, float]) -> None:
    print(
        f"{strategy:<3s} | "
        f"Acc: {metrics['Acc']:.2f}% | "
        f"F1: {metrics['F1']:.2f}% | "
        f"FAR: {metrics['FAR']:.2f}% | "
        f"MAR: {metrics['MAR']:.2f}% | "
        f"Fault sensitivity: {metrics['Sensitivity']:.2f}%"
    )


def run_speed(
    rpm: int,
    args: argparse.Namespace,
    device: torch.device,
) -> None:
    data_dir = resolve_data_dir(args, rpm)
    model_path = resolve_model_path(args, rpm)
    class_map = get_class_map(rpm)
    display_class_order = get_display_class_order(rpm)
    if class_map["NR"] != NORMAL_IDX:
        raise RuntimeError(f"Unexpected NR output index for {rpm} rpm checkpoint.")

    speed_output_dir = args.output_dir.expanduser().resolve() / f"{rpm}rpm"
    speed_output_dir.mkdir(parents=True, exist_ok=True)
    confusion_dir = speed_output_dir / f"confusion_matrices_w{args.window}"

    print("\n" + "#" * 110)
    print(f"RPM: {rpm}")
    print(f"Data directory: {data_dir}")
    print(f"Model checkpoint: {model_path}")
    print(f"Device: {device}")
    print(f"Temporal window: {args.window}")
    print(f"Temporal step: {args.step}")
    ordered_mapping = ", ".join(
        f"{index}={name}" for index, name in enumerate(MODEL_CLASS_ORDER[rpm])
    )
    print(f"Model output mapping: {ordered_mapping}")
    print("#" * 110)

    model = load_model(model_path, device)

    summary_rows: List[Dict[str, object]] = []
    recall_rows: List[Dict[str, object]] = []
    bootstrap_metric_rows: List[Dict[str, object]] = []
    bootstrap_difference_rows: List[Dict[str, object]] = []

    for location, folder_name in LOCATION_FOLDERS.items():
        location_path = data_dir / folder_name
        print(f"\nEvaluating {location}: {location_path}")

        recordings = load_recordings_from_path(
            location_path,
            rpm=rpm,
            filter_filenames_by_rpm=not args.disable_rpm_filename_filter,
        )

        if not recordings:
            print(f"No valid recordings found for {location}.")
            continue

        print(f"Number of recordings: {len(recordings)}")

        raw_probabilities_all: List[np.ndarray] = []
        raw_trues_all: List[np.ndarray] = []
        tmv_predictions_all: List[int] = []
        tma_predictions_all: List[int] = []
        tmp_predictions_all: List[int] = []
        temporal_trues_all: List[int] = []
        bootstrap_records: List[Dict[str, object]] = []

        for recording in recordings:
            probabilities, recording_trues = infer_recording(
                model,
                recording,
                batch_size=args.batch_size,
                device=device,
            )

            if probabilities.size == 0:
                continue

            raw_predictions_recording = np.argmax(probabilities, axis=1)
            raw_start = len(raw_probabilities_all)
            window_start = len(tmp_predictions_all)

            raw_probabilities_all.extend(probabilities)
            raw_trues_all.extend(recording_trues)

            true_label = int(recording_trues[0])
            tmv_rec, tma_rec, tmp_rec, temporal_trues_rec = temporal_predictions(
                probabilities,
                raw_predictions_recording,
                true_label=true_label,
                window=args.window,
                step=args.step,
            )

            tmv_predictions_all.extend(tmv_rec)
            tma_predictions_all.extend(tma_rec)
            tmp_predictions_all.extend(tmp_rec)
            temporal_trues_all.extend(temporal_trues_rec)

            bootstrap_records.append(
                {
                    "file": recording["file"],
                    "label_code": true_label,
                    "raw_slice": (raw_start, len(raw_probabilities_all)),
                    "window_slice": (window_start, len(tmp_predictions_all)),
                }
            )

        raw_probabilities_array = np.asarray(raw_probabilities_all)
        raw_trues_array = np.asarray(raw_trues_all)
        tmv_predictions_array = np.asarray(tmv_predictions_all)
        tma_predictions_array = np.asarray(tma_predictions_all)
        tmp_predictions_array = np.asarray(tmp_predictions_all)
        temporal_trues_array = np.asarray(temporal_trues_all)

        if len(raw_probabilities_array) == 0 or len(temporal_trues_array) == 0:
            print(f"Insufficient samples for {location}.")
            continue

        raw_predictions_array = np.argmax(raw_probabilities_array, axis=1)

        predictions_by_strategy = {
            "Raw": (raw_trues_array, raw_predictions_array),
            "TMV": (temporal_trues_array, tmv_predictions_array),
            "TMA": (temporal_trues_array, tma_predictions_array),
            "TMP": (temporal_trues_array, tmp_predictions_array),
        }

        print("\n" + "=" * 100)
        print(f"RESULTS | {rpm} rpm | {location}")
        print("=" * 100)

        for strategy in BOOT_STRATEGIES:
            trues, preds = predictions_by_strategy[strategy]
            metrics = calc_metrics(trues, preds)
            print_metrics(strategy, metrics)

            summary_rows.append(
                {
                    "rpm": rpm,
                    "location": location,
                    "strategy": strategy,
                    **metrics,
                }
            )

            class_recall = calc_classwise_recall(trues, preds, display_class_order)
            recall_rows.append(
                {
                    "rpm": rpm,
                    "location": location,
                    "strategy": strategy,
                    **class_recall,
                }
            )

        print("\nClass-wise recall (%)")
        for strategy in BOOT_STRATEGIES:
            trues, preds = predictions_by_strategy[strategy]
            class_recall = calc_classwise_recall(trues, preds, display_class_order)
            formatted = " | ".join(
                f"{name}: {class_recall[name]:.2f}%" for name in DISPLAY_CLASS_NAMES
            )
            print(f"{strategy:<3s} | {formatted}")

        if args.bootstrap_resamples > 0:
            metric_rows, difference_rows = run_recording_bootstrap(
                rpm=rpm,
                location=location,
                bootstrap_records=bootstrap_records,
                raw_predictions=raw_predictions_array,
                tmv_predictions=tmv_predictions_array,
                tma_predictions=tma_predictions_array,
                tmp_predictions=tmp_predictions_array,
                n_resamples=args.bootstrap_resamples,
                seed=args.bootstrap_seed,
            )
            bootstrap_metric_rows.extend(metric_rows)
            bootstrap_difference_rows.extend(difference_rows)

        if not args.no_confusion_matrix:
            location_tag = location.replace(" ", "_")
            save_confusion_matrix(
                raw_trues_array,
                raw_predictions_array,
                title=f"{location} | Raw inference",
                output_path=confusion_dir / f"{rpm}rpm_{location_tag}_Raw_CM",
                display_class_order=display_class_order,
            )
            save_confusion_matrix(
                temporal_trues_array,
                tmp_predictions_array,
                title=f"{location} | TMP",
                output_path=confusion_dir / f"{rpm}rpm_{location_tag}_TMP_w{args.window}_CM",
                display_class_order=display_class_order,
            )

    if summary_rows:
        pd.DataFrame(summary_rows).to_csv(
            speed_output_dir / "metrics_summary.csv",
            index=False,
        )
    if recall_rows:
        pd.DataFrame(recall_rows).to_csv(
            speed_output_dir / "classwise_recall.csv",
            index=False,
        )
    if bootstrap_metric_rows:
        pd.DataFrame(bootstrap_metric_rows).to_csv(
            speed_output_dir / "bootstrap_ci_metrics.csv",
            index=False,
        )
    if bootstrap_difference_rows:
        pd.DataFrame(bootstrap_difference_rows).to_csv(
            speed_output_dir / "bootstrap_ci_paired_differences.csv",
            index=False,
        )

    print(f"\nSaved outputs to: {speed_output_dir}")


def main() -> None:
    args = parse_args()
    device = resolve_device(args.device)

    if args.rpm == "all":
        rpms = SUPPORTED_RPMS
    else:
        rpms = (int(args.rpm),)

    for rpm in rpms:
        run_speed(rpm, args, device)

    print("\nInference completed successfully.")


if __name__ == "__main__":
    main()
