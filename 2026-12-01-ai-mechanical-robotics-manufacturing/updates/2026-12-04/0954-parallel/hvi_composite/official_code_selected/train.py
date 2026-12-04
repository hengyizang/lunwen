# 3dcnn_biphasic_composite_analysis.py
import os
import math
import random
import numpy as np
import tensorflow as tf
from pathlib import Path
from tensorflow import keras
from tensorflow.keras import layers
import tensorflow.keras.backend as K
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


# ---------------- GPU config (optional) ----------------
gpus = tf.config.list_physical_devices('GPU')
if gpus:
    try:
        for gpu in gpus:
            tf.config.experimental.set_memory_growth(gpu, True)
    except Exception as e:
        print("Warning: could not set memory growth:", e)


# ---------------- Custom Loss (if you want to use later) ----------------
def root_mean_squared_log_error(y_true, y_pred):
    """RMSLE loss."""
    msle = tf.keras.losses.MeanSquaredLogarithmicError()
    return K.sqrt(msle(y_true, y_pred))


# ---------------- Model ----------------
def get_model(width=15, height=15, depth=15):
    """3D CNN for biphasic composite regression (2 outputs)."""
    inputs = keras.Input((width, height, depth, 1))  # channel-last

    x = layers.Conv3D(filters=32, kernel_size=3, activation="relu")(inputs)
    x = layers.MaxPool3D(pool_size=2)(x)
    x = layers.BatchNormalization()(x)

    x = layers.Conv3D(filters=64, kernel_size=3, activation="relu")(x)
    x = layers.MaxPool3D(pool_size=2)(x)
    x = layers.BatchNormalization()(x)

    x = layers.GlobalAveragePooling3D()(x)
    x = layers.Dense(256, activation="relu")(x)
    x = layers.Dense(128, activation="relu")(x)
    x = layers.Dense(64, activation="relu")(x)

    outputs = layers.Dense(2)(x)  # linear regression head
    return keras.Model(inputs, outputs, name="3dcnn")


# ---------------- Data split ----------------
def shuttle_data(input_data, output_data):
    """Shuffle and split into train/val/test (0.8/0.1/0.1)."""
    if len(input_data) != len(output_data):
        raise ValueError("Input feature count and label count do not match")

    random.seed(4)
    ind = list(range(len(input_data)))
    random.shuffle(ind)

    n = len(ind)
    n_tr = round(0.8 * n)
    n_val = round(0.9 * n)

    idx_tr = ind[:n_tr]
    idx_val = ind[n_tr:n_val]
    idx_te = ind[n_val:]

    X_train = input_data[idx_tr]
    X_val   = input_data[idx_val]
    X_test  = input_data[idx_te]

    Y_train = output_data[idx_tr]
    Y_val   = output_data[idx_val]
    Y_test  = output_data[idx_te]
    return X_train, X_val, X_test, Y_train, Y_val, Y_test


# ---------------- Main ----------------
if __name__ == "__main__":
    # Build & compile
    model = get_model(width=15, height=15, depth=15)
    model.summary()

    initial_learning_rate = 1e-3
    lr_schedule = keras.optimizers.schedules.ExponentialDecay(
        initial_learning_rate, decay_steps=50, decay_rate=0.96, staircase=True
    )

    model.compile(
        loss=tf.keras.losses.MeanSquaredError(name='loss'),
        optimizer=keras.optimizers.Adam(learning_rate=lr_schedule),
        metrics=["mse"],
    )

    early_stopping_cb = keras.callbacks.EarlyStopping(
        monitor="val_mse",
        patience=20,
        restore_best_weights=True,
    )

    # Load & shape data
    script_dir = Path(__file__).resolve().parent
    input_arr  = np.loadtxt(script_dir / 'training_dataset' / 'input_microstructure.txt').astype(np.float32)
    output_arr = np.loadtxt(script_dir / 'training_dataset' / 'output_SED_Stress.txt').astype(np.float32)

    input_all_data  = input_arr.reshape(-1, 15, 15, 15)
    output_all_data = output_arr.reshape(-1, 2)

    # subset if desired
    Input_data  = input_all_data[:12002]
    Output_data = output_all_data[:12002]

    # add channel dim: (N, 15, 15, 15, 1)
    Input_data = np.expand_dims(Input_data, axis=-1).astype(np.float32)

    X_train, X_val, X_test, Y_train, Y_val, Y_test = shuttle_data(Input_data, Output_data)

    # Train
    history = model.fit(
        X_train, Y_train,
        batch_size=20,
        epochs=100,
        validation_data=(X_val, Y_val),
        verbose=1
    )

    # Plot
    fig, ax = plt.subplots(1, 2, figsize=(18, 4))
    ax = ax.ravel()

    def safe_log(vals, eps=1e-12):
        vals = np.array(vals, dtype=np.float64)
        vals = np.clip(vals, eps, None)
        return np.log(vals)

    train_mse = history.history.get("mse", [])
    val_mse   = history.history.get("val_mse", [])
    ax[0].plot(safe_log(train_mse))
    ax[0].plot(safe_log(val_mse))
    ax[0].set_title("Model log(MSE)")
    ax[0].set_xlabel("Epochs")
    ax[0].set_ylabel("log(MSE)")
    ax[0].legend(["train", "val"])

    train_loss = history.history.get("loss", [])
    val_loss   = history.history.get("val_loss", [])
    ax[1].plot(train_loss)
    ax[1].plot(val_loss)
    ax[1].set_title("Model Loss")
    ax[1].set_xlabel("Epochs")
    ax[1].set_ylabel("Loss (MSE)")
    ax[1].legend(["train", "val"])

    plt.tight_layout()
    # plt.savefig("/trained_results/training_curves.png", dpi=200)

    # Save
    # model_dir = Path("./trained_model")
    # model_dir.mkdir(parents=True, exist_ok=True)

    # Save in the modern Keras format
    # model.save(model_dir / "3dcnn_trained_model.keras")
