import argparse
import os
import random

import numpy as np
import pandas as pd
from scipy.fftpack import fft

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
from sklearn.metrics import accuracy_score, f1_score


WINDOW_SIZE = 1000
STRIDE = 100
BATCH_SIZE = 64
EPOCHS = 50
LEARNING_RATE = 1e-4
DEFAULT_SEED = 42

# Output-label mappings used by the speed-specific models.
# Aliases are included so that both legacy and standardized folder names work.
CLASS_MAPS = {
    500: {
        "ef": 0,
        "0.5mmf": 0,
        "bf": 1,
        "mf": 2,
        "nr": 3,
        "normal": 3,
        "sf": 4,
        "saf": 4,
    },
    750: {
        "bf": 0,
        "ef": 1,
        "0.5mmf": 1,
        "mf": 2,
        "nr": 3,
        "normal": 3,
        "sf": 4,
        "saf": 4,
    },
    1000: {
        "bf": 0,
        "ef": 1,
        "0.5mmf": 1,
        "mf": 2,
        "nr": 3,
        "normal": 3,
        "sf": 4,
        "saf": 4,
    },
}

CHECKPOINT_NAMES = {
    500: "best_CNN_LSTM_baseline_5Class.pth",
    750: "best_750rpm_Train.pth",
    1000: "best_1000rpm_Train.pth",
}


def set_seed(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def normalize_label_name(name):
    return name.strip().lower()


def compute_log_fft(window):
    processed_axes = []

    for axis in range(3):
        signal = window[:, axis]
        signal = signal - np.mean(signal)

        fft_value = np.abs(fft(signal))[: len(signal) // 2]
        fft_log = 20 * np.log10(fft_value + 1e-6)
        fft_norm = (fft_log - np.mean(fft_log)) / (
            np.std(fft_log) + 1e-6
        )

        processed_axes.append(fft_norm)

    return np.asarray(processed_axes, dtype=np.float32)


class BaselineVibrationDataset(Dataset):
    def __init__(self, data_x, data_y):
        self.x = data_x
        self.y = torch.as_tensor(data_y, dtype=torch.long)

    def __len__(self):
        return len(self.x)

    def __getitem__(self, index):
        feature = compute_log_fft(self.x[index].copy())
        return torch.from_numpy(feature), self.y[index]


def load_data_from_path(path, class_map, rpm_tag):
    all_x = []
    all_y = []

    if not os.path.isdir(path):
        raise FileNotFoundError(f"Dataset folder not found: {path}")

    for label_name in sorted(os.listdir(path)):
        class_dir = os.path.join(path, label_name)

        if not os.path.isdir(class_dir):
            continue

        normalized_name = normalize_label_name(label_name)
        if normalized_name not in class_map:
            print(f"Skipping unknown class folder: {class_dir}")
            continue

        label_code = class_map[normalized_name]

        for filename in sorted(os.listdir(class_dir)):
            if not filename.lower().endswith(".csv"):
                continue

            if rpm_tag and rpm_tag not in filename.lower():
                continue

            file_path = os.path.join(class_dir, filename)

            try:
                df = pd.read_csv(file_path).dropna()

                if {"ax", "ay", "az"}.issubset(df.columns):
                    values = df[["ax", "ay", "az"]].to_numpy()
                else:
                    values = df.iloc[:, :3].to_numpy()

                if len(values) < WINDOW_SIZE:
                    print(f"Skipping short recording: {file_path}")
                    continue

                # Reproduces the segmentation rule used in training.
                for start in range(
                    0,
                    len(values) - WINDOW_SIZE,
                    STRIDE,
                ):
                    all_x.append(
                        values[start : start + WINDOW_SIZE]
                    )
                    all_y.append(label_code)

            except Exception as exc:
                print(f"Warning: failed to read {file_path}: {exc}")

    if len(all_x) == 0:
        raise RuntimeError(
            f"No valid segments were loaded from {path}. "
            f"Check the folder structure and RPM tag '{rpm_tag}'."
        )

    return np.asarray(all_x), np.asarray(all_y, dtype=np.int64)


class BaselineMulticlassCRNN(nn.Module):
    def __init__(self, num_classes=5):
        super().__init__()

        self.feature_extractor = nn.Sequential(
            nn.Conv1d(
                3,
                32,
                kernel_size=15,
                stride=2,
                padding=7,
            ),
            nn.BatchNorm1d(32),
            nn.ReLU(),
            nn.MaxPool1d(2),
            nn.Dropout(0.2),

            nn.Conv1d(
                32,
                64,
                kernel_size=7,
                stride=1,
                padding=3,
            ),
            nn.BatchNorm1d(64),
            nn.ReLU(),
            nn.MaxPool1d(2),
            nn.Dropout(0.2),

            nn.Conv1d(
                64,
                128,
                kernel_size=5,
                stride=1,
                padding=2,
            ),
            nn.BatchNorm1d(128),
            nn.ReLU(),
            nn.MaxPool1d(2),

            nn.Conv1d(
                128,
                256,
                kernel_size=3,
                stride=1,
                padding=1,
            ),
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
            nn.Linear(128 * 2, 64),
            nn.BatchNorm1d(64),
            nn.ReLU(),
            nn.Dropout(0.4),
            nn.Linear(64, num_classes),
        )

    def forward(self, x):
        features = self.feature_extractor(x).permute(0, 2, 1)
        lstm_out, _ = self.lstm(features)
        feature_vector = lstm_out[:, -1, :]
        return self.class_classifier(feature_vector)


def evaluate_loader(model, loader, device, normal_idx=3):
    model.eval()

    predictions = []
    targets = []

    with torch.no_grad():
        for x, y in loader:
            x = x.to(device)
            y = y.to(device)

            logits = model(x)
            pred = torch.argmax(logits, dim=1)

            predictions.extend(pred.cpu().numpy())
            targets.extend(y.cpu().numpy())

    predictions = np.asarray(predictions)
    targets = np.asarray(targets)

    accuracy = accuracy_score(targets, predictions) * 100
    macro_f1 = (
        f1_score(targets, predictions, average="macro") * 100
    )

    normal_mask = targets == normal_idx
    total_normals = np.sum(normal_mask)
    false_alarms = np.sum(
        predictions[normal_mask] != normal_idx
    )

    far = (
        false_alarms / total_normals * 100
        if total_normals > 0
        else 0.0
    )

    return accuracy, macro_f1, far


def make_loader(
    x,
    y,
    batch_size,
    shuffle,
    drop_last=False,
):
    return DataLoader(
        BaselineVibrationDataset(x, y),
        batch_size=batch_size,
        shuffle=shuffle,
        drop_last=drop_last,
    )


def parse_args():
    parser = argparse.ArgumentParser(
        description=(
            "Train one speed-specific 1D-CNN-BiLSTM "
            "PMSM fault-diagnosis model."
        )
    )

    parser.add_argument(
        "--rpm",
        type=int,
        choices=[500, 750, 1000],
        required=True,
        help="Rotational speed of the model to train.",
    )

    parser.add_argument(
        "--data-dir",
        default=None,
        help=(
            "Speed-specific dataset root. If omitted, "
            "./Motor_Data_<RPM>rpm is used."
        ),
    )

    parser.add_argument(
        "--save-dir",
        default=None,
        help=(
            "Checkpoint output directory. If omitted, "
            "./Saved_Models_Baseline is used."
        ),
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=DEFAULT_SEED,
        help="Random seed for this training run.",
    )

    parser.add_argument(
        "--epochs",
        type=int,
        default=EPOCHS,
    )

    parser.add_argument(
        "--batch-size",
        type=int,
        default=BATCH_SIZE,
    )

    parser.add_argument(
        "--learning-rate",
        type=float,
        default=LEARNING_RATE,
    )

    return parser.parse_args()


def main():
    args = parse_args()

    script_dir = os.path.dirname(
        os.path.abspath(__file__)
    )

    if args.data_dir is None:
        data_dir = os.path.join(
            script_dir,
            f"Motor_Data_{args.rpm}rpm",
        )
    else:
        data_dir = os.path.abspath(args.data_dir)

    if args.save_dir is None:
        save_dir = os.path.join(
            script_dir,
            "Saved_Models_Baseline",
        )
    else:
        save_dir = os.path.abspath(args.save_dir)

    os.makedirs(save_dir, exist_ok=True)

    source_path = os.path.join(
        data_dir,
        "LocS_Train_Clean",
    )
    target_path = os.path.join(
        data_dir,
        "LocS_Train_Noise",
    )
    valid_clean_path = os.path.join(
        data_dir,
        "LocS_Val_Clean",
    )
    valid_noise_path = os.path.join(
        data_dir,
        "LocC_Val_Test_Noise",
    )

    class_map = CLASS_MAPS[args.rpm]
    rpm_tag = f"{args.rpm}rpm"

    set_seed(args.seed)

    device = torch.device(
        "cuda"
        if torch.cuda.is_available()
        else "cpu"
    )

    print("=" * 72)
    print("PMSM FAULT-DIAGNOSIS TRAINING")
    print("=" * 72)
    print(f"RPM       : {args.rpm}")
    print(f"Seed      : {args.seed}")
    print(f"Device    : {device}")
    print(f"Data      : {data_dir}")
    print(f"Save      : {save_dir}")
    print(f"Class map : {class_map}")
    print("=" * 72)

    print("\nLoading data...")

    src_x, src_y = load_data_from_path(
        source_path,
        class_map,
        rpm_tag,
    )
    tgt_x, tgt_y = load_data_from_path(
        target_path,
        class_map,
        rpm_tag,
    )
    val_clean_x, val_clean_y = load_data_from_path(
        valid_clean_path,
        class_map,
        rpm_tag,
    )
    val_noise_x, val_noise_y = load_data_from_path(
        valid_noise_path,
        class_map,
        rpm_tag,
    )

    print(
        "Segments | "
        f"source={len(src_y)}, "
        f"target={len(tgt_y)}, "
        f"val_clean={len(val_clean_y)}, "
        f"val_noise={len(val_noise_y)}"
    )

    src_loader = make_loader(
        src_x,
        src_y,
        args.batch_size,
        shuffle=True,
        drop_last=True,
    )

    tgt_loader = make_loader(
        tgt_x,
        tgt_y,
        args.batch_size,
        shuffle=True,
        drop_last=True,
    )

    val_clean_loader = make_loader(
        val_clean_x,
        val_clean_y,
        args.batch_size,
        shuffle=False,
    )

    val_noise_loader = make_loader(
        val_noise_x,
        val_noise_y,
        args.batch_size,
        shuffle=False,
    )

    model = BaselineMulticlassCRNN(
        num_classes=5
    ).to(device)

    optimizer = optim.Adam(
        model.parameters(),
        lr=args.learning_rate,
    )

    criterion = nn.CrossEntropyLoss()

    best_score = -np.inf

    save_path = os.path.join(
        save_dir,
        CHECKPOINT_NAMES[args.rpm],
    )

    num_steps = max(
        len(src_loader),
        len(tgt_loader),
    )

    if num_steps == 0:
        raise RuntimeError(
            "A training DataLoader is empty. "
            "Check dataset size and batch size."
        )

    print("\nTraining started.")

    for epoch in range(args.epochs):
        model.train()

        src_iter = iter(src_loader)
        tgt_iter = iter(tgt_loader)

        epoch_loss = 0.0

        for _ in range(num_steps):
            try:
                x_source, y_source = next(src_iter)
            except StopIteration:
                src_iter = iter(src_loader)
                x_source, y_source = next(src_iter)

            try:
                x_target, y_target = next(tgt_iter)
            except StopIteration:
                tgt_iter = iter(tgt_loader)
                x_target, y_target = next(tgt_iter)

            x_source = x_source.to(device)
            y_source = y_source.to(device)
            x_target = x_target.to(device)
            y_target = y_target.to(device)

            optimizer.zero_grad()

            source_logits = model(x_source)
            source_loss = criterion(
                source_logits,
                y_source,
            )

            target_logits = model(x_target)
            target_loss = criterion(
                target_logits,
                y_target,
            )

            loss = source_loss + target_loss
            loss.backward()
            optimizer.step()

            epoch_loss += loss.item()

        average_loss = epoch_loss / num_steps

        clean_acc, clean_f1, clean_far = evaluate_loader(
            model,
            val_clean_loader,
            device,
        )

        noise_acc, noise_f1, noise_far = evaluate_loader(
            model,
            val_noise_loader,
            device,
        )

        score = (
            clean_acc + noise_acc
        ) / 2.0

        print(
            f"Epoch {epoch + 1:02d} | "
            f"Loss: {average_loss:.4f} | "
            f"Score: {score:.2f}"
        )

        print(
            f"  Clean | "
            f"Acc: {clean_acc:.2f}% | "
            f"F1: {clean_f1:.2f}% | "
            f"FAR: {clean_far:.2f}%"
        )

        print(
            f"  Noise | "
            f"Acc: {noise_acc:.2f}% | "
            f"F1: {noise_f1:.2f}% | "
            f"FAR: {noise_far:.2f}%"
        )

        if score >= best_score:
            best_score = score
            torch.save(
                model.state_dict(),
                save_path,
            )

            print(
                f"  Saved best checkpoint "
                f"(score={best_score:.2f})"
            )

    print("\nTraining completed.")
    print(f"Best score : {best_score:.2f}")
    print(f"Checkpoint : {save_path}")


if __name__ == "__main__":
    main()
