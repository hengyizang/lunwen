from __future__ import annotations

import argparse
import csv
import gc
import os
import subprocess
import shutil
import sys
import time
from pathlib import Path

import numpy as np


BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
DEFAULT_MODEL_PATH = PROJECT_DIR / "trained_model" / "my_model.h5"
DEFAULT_INPUT_DIR = PROJECT_DIR / "prediction_outputs" / "Results"
DEFAULT_OUTPUT_DIR = PROJECT_DIR / "prediction_outputs" / "Regenerated_from_model"

PREDICTION_FILES = {
    "SED": "SED_predictions-allper.txt",
    "Stress": "Stress_predictions-allper.txt",
}

# Matches the column order used by the trained model:
# predictions[:, 0] -> SED, predictions[:, 1] -> Stress.
# The trained model also has a third output, but this project exports only
# the two manuscript targets.
OUTPUT_COLUMNS = {
    "SED": 0,
    "Stress": 1,
}

OUTPUT_SCALES = {
    "SED": 1.0,
    "Stress": 10.0,
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Run my_model.h5 on each stiff-unit folder label.txt file and "
            "write SED and Stress predictions."
        )
    )
    parser.add_argument("--model", type=Path, default=DEFAULT_MODEL_PATH)
    parser.add_argument("--input-dir", type=Path, default=DEFAULT_INPUT_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument(
        "--batch-size",
        type=int,
        default=64,
        help="Keras prediction batch size.",
    )
    parser.add_argument(
        "--chunk-size",
        type=int,
        default=512,
        help="Number of label rows to read and predict at a time.",
    )
    parser.add_argument(
        "--retries",
        type=int,
        default=3,
        help="Worker retry count for transient TensorFlow process crashes.",
    )
    parser.add_argument(
        "--device",
        default="cpu",
        help='CUDA_VISIBLE_DEVICES value. Use "cpu" to force CPU.',
    )
    parser.add_argument(
        "--atol",
        type=float,
        default=1e-5,
        help="Absolute tolerance for numpy.allclose comparison.",
    )
    parser.add_argument(
        "--rtol",
        type=float,
        default=1e-5,
        help="Relative tolerance for numpy.allclose comparison.",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Delete the generated output folder first if it already exists.",
    )
    parser.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument(
        "--per",
        "--folder",
        dest="per",
        nargs="*",
        help='Optional folder names to process, such as "96%_stiff_units".',
    )
    return parser.parse_args()


def ratio_value(path: Path) -> int:
    name = path.name
    if name.endswith("%_stiff_units"):
        return int(name.split("%", 1)[0])
    if name.endswith("per"):
        return 100 - int(name[:-3])
    raise ValueError(f"Unexpected ratio folder name: {path.name}")


def find_ratio_dirs(input_dir: Path, selected: list[str] | None) -> list[Path]:
    ratio_dirs = [
        path
        for path in input_dir.iterdir()
        if path.is_dir()
    ]
    ratio_dirs = [path for path in ratio_dirs if _is_ratio_dir(path)]
    if selected:
        selected_set = set(selected)
        ratio_dirs = [path for path in ratio_dirs if path.name in selected_set]
        missing = sorted(selected_set - {path.name for path in ratio_dirs})
        if missing:
            raise FileNotFoundError(f"Requested ratio folders not found: {missing}")
    return sorted(ratio_dirs, key=ratio_value)


def _is_ratio_dir(path: Path) -> bool:
    try:
        ratio_value(path)
    except ValueError:
        return False
    return True


def prepare_output_dir(output_dir: Path, overwrite: bool) -> None:
    if output_dir.exists():
        if not overwrite:
            raise FileExistsError(
                f"Output folder already exists: {output_dir}. "
                "Use --overwrite to regenerate it."
            )
        resolved = output_dir.resolve()
        if resolved in {PROJECT_DIR.resolve(), BASE_DIR.resolve()}:
            raise ValueError(f"Refusing to delete unexpected folder: {output_dir}")
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)


def iter_label_batches(label_path: Path, chunk_size: int):
    rows: list[np.ndarray] = []
    expected_columns = 15 * 15 * 15
    with label_path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            stripped = line.strip()
            if not stripped:
                raise ValueError(f"Blank label row in {label_path} at line {line_number}")
            row = np.fromstring(stripped, sep=" ", dtype=np.float32)
            if row.shape[0] != expected_columns:
                raise ValueError(
                    f"{label_path} line {line_number} has {row.shape[0]} columns; "
                    f"expected {expected_columns}."
                )
            rows.append(row)
            if len(rows) >= chunk_size:
                batch = np.vstack(rows).reshape(-1, 15, 15, 15, 1)
                yield batch
                rows.clear()
        if rows:
            batch = np.vstack(rows).reshape(-1, 15, 15, 15, 1)
            yield batch


def predict_label_file(
    model,
    label_path: Path,
    batch_size: int,
    chunk_size: int,
) -> tuple[np.ndarray, int]:
    prediction_chunks: list[np.ndarray] = []
    label_rows = 0
    for input_batch in iter_label_batches(label_path, chunk_size):
        label_rows += int(input_batch.shape[0])
        prediction_chunk = model(input_batch, training=False).numpy()
        prediction_chunks.append(np.asarray(prediction_chunk, dtype=np.float64))
        del input_batch, prediction_chunk
        gc.collect()
    if not prediction_chunks:
        raise ValueError(f"No label rows found in {label_path}")
    predictions = np.vstack(prediction_chunks)
    return predictions, label_rows


def write_vector(path: Path, values: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    np.savetxt(path, values.reshape(-1), fmt="%.15g")


def copy_combined_inputs(ratio_dir: Path, output_ratio_dir: Path) -> None:
    thermal_name = f"thermal_k_result_{ratio_dir.name}.txt"
    for file_name in ("label.txt",):
        source_path = ratio_dir / file_name
        if not source_path.exists():
            raise FileNotFoundError(f"Missing source file to copy: {source_path}")
        shutil.copy2(source_path, output_ratio_dir / file_name)
    thermal_path = ratio_dir / thermal_name
    if thermal_path.exists():
        shutil.copy2(thermal_path, output_ratio_dir / thermal_name)


def count_lines(path: Path) -> int:
    count = 0
    with path.open("r", encoding="utf-8") as handle:
        for count, _ in enumerate(handle, start=1):
            pass
    return count


def compare_prediction(
    reference_path: Path,
    generated: np.ndarray,
    atol: float,
    rtol: float,
) -> dict[str, object]:
    if not reference_path.exists():
        return {
            "status": "missing_reference",
            "reference_rows": "",
            "generated_rows": int(generated.shape[0]),
            "allclose": "",
            "max_abs_diff": "",
            "mean_abs_diff": "",
            "max_rel_diff": "",
        }

    reference = np.loadtxt(reference_path, dtype=np.float64).reshape(-1)
    generated64 = generated.astype(np.float64).reshape(-1)
    if reference.shape[0] != generated64.shape[0]:
        return {
            "status": "row_count_mismatch",
            "reference_rows": int(reference.shape[0]),
            "generated_rows": int(generated64.shape[0]),
            "allclose": False,
            "max_abs_diff": "",
            "mean_abs_diff": "",
            "max_rel_diff": "",
        }

    abs_diff = np.abs(reference - generated64)
    rel_diff = abs_diff / np.maximum(np.abs(reference), 1e-12)
    allclose = bool(np.allclose(reference, generated64, rtol=rtol, atol=atol))
    return {
        "status": "consistent" if allclose else "different",
        "reference_rows": int(reference.shape[0]),
        "generated_rows": int(generated64.shape[0]),
        "allclose": allclose,
        "max_abs_diff": f"{float(np.max(abs_diff)):.15g}",
        "mean_abs_diff": f"{float(np.mean(abs_diff)):.15g}",
        "max_rel_diff": f"{float(np.max(rel_diff)):.15g}",
    }


def compare_prediction_file(
    reference_path: Path,
    generated_path: Path,
    atol: float,
    rtol: float,
) -> dict[str, object]:
    if not generated_path.exists():
        return {
            "status": "missing_generated",
            "reference_rows": count_lines(reference_path) if reference_path.exists() else "",
            "generated_rows": "",
            "allclose": "",
            "max_abs_diff": "",
            "mean_abs_diff": "",
            "max_rel_diff": "",
        }
    generated = np.loadtxt(generated_path, dtype=np.float64).reshape(-1)
    return compare_prediction(reference_path, generated, atol, rtol)


def write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def configure_device(device: str) -> None:
    if device.lower() == "cpu":
        os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
    else:
        os.environ["CUDA_VISIBLE_DEVICES"] = device
    os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")


def run_worker(args: argparse.Namespace) -> None:
    if not args.per or len(args.per) != 1:
        raise ValueError("Worker mode requires exactly one --per folder.")

    configure_device(args.device)

    import tensorflow as tf
    from tensorflow import keras

    input_dir = args.input_dir.resolve()
    output_dir = args.output_dir.resolve()
    model_path = args.model.resolve()

    if not input_dir.exists():
        raise FileNotFoundError(f"Input folder not found: {input_dir}")
    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found: {model_path}")
    if input_dir.resolve() == output_dir.resolve() or input_dir.resolve().is_relative_to(
        output_dir.resolve()
    ):
        raise ValueError(
            "Output folder cannot be the input folder or a parent of the input folder."
        )

    ratio_dirs = find_ratio_dirs(input_dir, args.per)
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"TensorFlow: {tf.__version__}")
    print(f"Worker ratio: {ratio_dirs[0].name}", flush=True)

    model = keras.models.load_model(model_path, compile=False)
    if tuple(model.input_shape[1:]) != (15, 15, 15, 1):
        raise ValueError(f"Unexpected model input shape: {model.input_shape}")
    output_units = int(model.output_shape[-1])
    required_units = max(OUTPUT_COLUMNS.values()) + 1
    if output_units < required_units:
        raise ValueError(f"Unexpected model output shape: {model.output_shape}")

    ratio_dir = ratio_dirs[0]
    label_path = ratio_dir / "label.txt"
    if not label_path.exists():
        raise FileNotFoundError(f"Missing label input: {label_path}")

    print(f"Predicting {ratio_dir.name}...", flush=True)
    predictions, label_rows = predict_label_file(
        model,
        label_path,
        batch_size=args.batch_size,
        chunk_size=args.chunk_size,
    )
    if predictions.ndim != 2 or predictions.shape[1] < required_units:
        raise ValueError(
            f"Unexpected prediction shape for {ratio_dir.name}: "
            f"{predictions.shape}"
        )

    output_ratio_dir = output_dir / ratio_dir.name
    output_ratio_dir.mkdir(parents=True, exist_ok=True)
    copy_combined_inputs(ratio_dir, output_ratio_dir)

    for target_name, column_index in OUTPUT_COLUMNS.items():
        values = predictions[:, column_index] * OUTPUT_SCALES[target_name]
        output_file = output_ratio_dir / PREDICTION_FILES[target_name]
        write_vector(output_file, values)

    (output_ratio_dir / "worker_summary.csv").write_text(
        "ratio_folder,label_rows,prediction_rows,input_shape,prediction_shape\n"
        f"{ratio_dir.name},{label_rows},{predictions.shape[0]},"
        f"{label_rows}x15x15x15x1,"
        f"{'x'.join(str(item) for item in predictions.shape)}\n",
        encoding="ascii",
    )

    del predictions
    gc.collect()
    print(f"Finished {ratio_dir.name}.", flush=True)


def run_parent(args: argparse.Namespace) -> None:
    input_dir = args.input_dir.resolve()
    output_dir = args.output_dir.resolve()
    model_path = args.model.resolve()

    if not input_dir.exists():
        raise FileNotFoundError(f"Input folder not found: {input_dir}")
    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found: {model_path}")

    ratio_dirs = find_ratio_dirs(input_dir, args.per)
    prepare_output_dir(output_dir, args.overwrite)

    print(f"Model: {model_path}", flush=True)
    print(f"Input: {input_dir}", flush=True)
    print(f"Output: {output_dir}", flush=True)
    print(f"Ratios: {len(ratio_dirs)}", flush=True)

    for ratio_dir in ratio_dirs:
        print(f"Starting worker for {ratio_dir.name}...", flush=True)
        command = [
            sys.executable,
            "-u",
            str(Path(__file__).resolve()),
            "--worker",
            "--model",
            str(model_path),
            "--input-dir",
            str(input_dir),
            "--output-dir",
            str(output_dir),
            "--device",
            args.device,
            "--batch-size",
            str(args.batch_size),
            "--chunk-size",
            str(args.chunk_size),
            "--per",
            ratio_dir.name,
        ]
        for attempt in range(1, args.retries + 2):
            result = subprocess.run(command, cwd=BASE_DIR)
            if result.returncode == 0:
                break
            if attempt > args.retries:
                raise subprocess.CalledProcessError(result.returncode, command)
            print(
                f"Worker for {ratio_dir.name} failed with exit code "
                f"{result.returncode}; retry {attempt}/{args.retries}...",
                flush=True,
            )
            time.sleep(2)

    comparison_rows: list[dict[str, object]] = []
    run_rows: list[dict[str, object]] = []

    for ratio_dir in ratio_dirs:
        output_ratio_dir = output_dir / ratio_dir.name
        worker_summary = output_ratio_dir / "worker_summary.csv"
        if worker_summary.exists():
            with worker_summary.open("r", encoding="ascii", newline="") as handle:
                run_rows.extend(csv.DictReader(handle))
        else:
            generated_rows = count_lines(
                output_ratio_dir / PREDICTION_FILES["Stress"]
            )
            label_rows = count_lines(ratio_dir / "label.txt")
            run_rows.append(
                {
                    "ratio_folder": ratio_dir.name,
                    "label_rows": label_rows,
                    "prediction_rows": generated_rows,
                    "input_shape": f"{label_rows}x15x15x15x1",
                    "prediction_shape": f"{generated_rows}x{len(OUTPUT_COLUMNS)}",
                }
            )

        for target_name in OUTPUT_COLUMNS:
            reference_path = ratio_dir / PREDICTION_FILES[target_name]
            output_file = output_ratio_dir / PREDICTION_FILES[target_name]
            comparison = compare_prediction_file(
                reference_path,
                output_file,
                args.atol,
                args.rtol,
            )
            comparison_rows.append(
                {
                    "ratio_folder": ratio_dir.name,
                    "target": target_name,
                    "reference_file": str(reference_path),
                    "generated_file": str(output_file),
                    **comparison,
                }
            )

    write_csv(
        output_dir / "model_run_summary.csv",
        run_rows,
        [
            "ratio_folder",
            "label_rows",
            "prediction_rows",
            "input_shape",
            "prediction_shape",
        ],
    )
    write_csv(
        output_dir / "comparison_summary.csv",
        comparison_rows,
        [
            "ratio_folder",
            "target",
            "status",
            "reference_rows",
            "generated_rows",
            "allclose",
            "max_abs_diff",
            "mean_abs_diff",
            "max_rel_diff",
            "reference_file",
            "generated_file",
        ],
    )

    status_counts: dict[str, int] = {}
    for row in comparison_rows:
        status = str(row["status"])
        status_counts[status] = status_counts.get(status, 0) + 1

    notes = [
        "Regenerated_from_model",
        "Generated by predict_sed_stress.py from label.txt files and my_model.h5.",
        "Each stiff-unit folder copies label.txt and writes SED/Stress prediction files.",
        "Column mapping: SED=prediction[0], Stress=prediction[1]*10.",
        f"Processed stiff-unit folders: {len(ratio_dirs)}",
        "Comparison status counts:",
    ]
    notes.extend(f"- {key}: {value}" for key, value in sorted(status_counts.items()))
    (output_dir / "README_prediction_notes.txt").write_text(
        "\n".join(notes) + "\n",
        encoding="ascii",
    )

    print("Done.")
    for key, value in sorted(status_counts.items()):
        print(f"{key}: {value}")


def main() -> None:
    args = parse_args()
    if args.worker:
        run_worker(args)
    else:
        run_parent(args)


if __name__ == "__main__":
    main()
