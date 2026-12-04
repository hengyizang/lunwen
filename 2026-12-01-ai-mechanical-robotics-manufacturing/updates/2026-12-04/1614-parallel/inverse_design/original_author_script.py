import os
import pickle
import numpy as np
import pandas as pd
import tensorflow as tf
from tensorflow.keras.layers import *
from tensorflow.keras.models import *
from tensorflow.keras.optimizers import Adam
from sklearn.preprocessing import StandardScaler
import warnings
import gc
import sys

os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
warnings.filterwarnings('ignore')
np.random.seed(42)
tf.random.set_seed(42)
SAVE_DIR = "saved_models"
os.makedirs(SAVE_DIR, exist_ok=True)

def map_27_to_3d_grid(data_Y_27):
    batch_size = data_Y_27.shape[0]
    grid = np.zeros((batch_size, 3, 3, 3, 1), dtype=np.float32)
    mapping = {
        0: (0, 0, 0), 3: (0, 1, 0), 6: (0, 2, 0),
        1: (0, 0, 1), 4: (0, 1, 1), 7: (0, 2, 1),
        2: (0, 0, 2), 5: (0, 1, 2), 8: (0, 2, 2),
        9: (1, 0, 0), 15: (1, 1, 0), 21: (1, 2, 0),
        11: (1, 0, 1), 17: (1, 1, 1), 23: (1, 2, 1),
        13: (1, 0, 2), 19: (1, 1, 2), 25: (1, 2, 2),
        10: (2, 0, 0), 16: (2, 1, 0), 22: (2, 2, 0),
        12: (2, 0, 1), 18: (2, 1, 1), 24: (2, 2, 1),
        14: (2, 0, 2), 20: (2, 1, 2), 26: (2, 2, 2)
    }
    for old_idx, (z, x, y) in mapping.items():
        grid[:, z, x, y, 0] = data_Y_27[:, old_idx]
    return grid

class StraightThroughEstimator(Layer):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
    def call(self, x):
        binary = tf.cast(x > 0.5, tf.float32)
        return x + tf.stop_gradient(binary - x)
    def get_config(self):
        return super().get_config()

def build_forward_model():
    inp = Input(shape=(3, 3, 3, 1))
    x = Conv3D(16, kernel_size=2, padding='same', activation='relu')(inp)
    x = Conv3D(32, kernel_size=2, padding='valid', activation='relu')(x)
    x = Flatten()(x)
    x = Dense(64, activation='relu')(x)
    out = Dense(21, activation='linear')(x)
    return Model(inp, out, name="ForwardModel")

class PhysicsBroadcast(Layer):
    def call(self, inputs):
        x, feat = inputs
        s = tf.shape(x)
        feat_expanded = tf.reshape(feat, [-1, 1, 1, 1, 32])
        feat_spatial = tf.tile(feat_expanded, [1, s[1], s[2], s[3], 1])
        return tf.concat([x, feat_spatial], axis=-1)

def build_improved_generator(latent_dim=21, use_ste=True):
    stress_inp = Input(shape=(latent_dim,), name='Stress_Goal')
    noise_inp = Input(shape=(None, None, None, 1), name='Noise_Template')
    stress_feat = Dense(32, activation='relu')(stress_inp)
    x = Conv3D(32, kernel_size=3, padding='same', activation='relu')(noise_inp)
    x = PhysicsBroadcast()([x, stress_feat])
    x = Conv3D(16, kernel_size=3, padding='same', activation='relu')(x)
    x = BatchNormalization()(x)
    logits = Conv3D(1, kernel_size=3, padding='same')(x)
    probs = tf.sigmoid(logits)
    if use_ste:
        outputs = StraightThroughEstimator()(probs)
    else:
        outputs = probs
    model = Model([stress_inp, noise_inp], outputs, name="ImprovedGenerator")
    model.probs_model = Model([stress_inp, noise_inp], probs, name="ProbabilityOutput")
    return model

class CombinedLoss:
    def __init__(self, lambda_binary=0.1):
        self.lambda_binary = lambda_binary
    def binary_regularization_loss(self, probs):
        impurity = probs * (1 - probs)
        return tf.reduce_mean(impurity * 4)
    def __call__(self, y_true, y_pred, probs):
        mse_loss = tf.reduce_mean(tf.square(y_true - y_pred))
        binary_loss = self.binary_regularization_loss(probs)
        total_loss = mse_loss + self.lambda_binary * binary_loss
        return total_loss, mse_loss, binary_loss

def train_improved_generator(generator, forward_model, X_data,
                             input_size=3, batch_size=4, lr=1e-4,
                             lambda_binary=0.1, current_epoch=0):
    forward_model.trainable = False
    optimizer = tf.keras.optimizers.Adam(learning_rate=lr)
    loss_fn = CombinedLoss(lambda_binary=lambda_binary)
    n_samples = len(X_data)
    batch_size = min(batch_size, 4)
    total_loss = 0
    total_mse = 0
    total_binary_loss = 0
    n_batches = 0
    for start_idx in range(0, n_samples, batch_size):
        end_idx = min(start_idx + batch_size, n_samples)
        batch_X = X_data[start_idx:end_idx]
        with tf.GradientTape() as tape:
            batch_size_actual = len(batch_X)
            noise = tf.random.normal([batch_size_actual, input_size, input_size, input_size, 1])
            gen_binary = generator([tf.constant(batch_X), noise], training=True)
            probs = generator.probs_model([tf.constant(batch_X), noise], training=True)
            pred = forward_model(gen_binary, training=False)
            loss, mse_loss, binary_loss = loss_fn(batch_X, pred, probs)
        grads = tape.gradient(loss, generator.trainable_variables)
        if grads is not None:
            grads = [tf.clip_by_norm(g, 0.5) if g is not None else g for g in grads]
            optimizer.apply_gradients(zip(grads, generator.trainable_variables))
        total_loss += float(loss)
        total_mse += float(mse_loss)
        total_binary_loss += float(binary_loss)
        n_batches += 1
        del noise, gen_binary, probs, pred
        if n_batches % 10 == 0:
            gc.collect()
    avg_loss = total_loss / n_batches if n_batches > 0 else 0
    avg_mse = total_mse / n_batches if n_batches > 0 else 0
    avg_binary = total_binary_loss / n_batches if n_batches > 0 else 0
    return avg_loss, avg_mse, avg_binary

def train_improved_stage(generator, forward_model, X_data, current_epoch,
                         stage_size=5, input_size=3, lambda_binary=0.1):
    for i in range(stage_size):
        epoch = current_epoch + i
        if epoch >= 300:
            break
        try:
            loss, mse_loss, binary_loss = train_improved_generator(
                generator, forward_model, X_data,
                input_size=input_size, batch_size=4, lr=1e-4,
                lambda_binary=lambda_binary,
                current_epoch=epoch
            )
            print(f"  Epoch {epoch + 1}: Loss={loss:.6f}, MSE={mse_loss:.6f}, Binary={binary_loss:.6f}")
            generator.save_weights("saved_models/generator_weights.h5")
            if (epoch + 1) % 10 == 0:
                generator.save_weights(f"saved_models/generator_epoch_{epoch + 1}.h5")
            with open("saved_models/progress.txt", 'w') as f:
                f.write(str(epoch + 1))
            sys.stdout.flush()
            gc.collect()
        except Exception as e:
            print(f"  Epoch {epoch + 1} training failed: {e}")
            import traceback
            traceback.print_exc()
            with open("saved_models/progress.txt", 'w') as f:
                f.write(str(epoch))
            raise e
    return current_epoch + stage_size

def prepare_improved_data():
    print("Preparing data...")
    if not os.path.exists('danxiangnew.csv'):
        print("Error: danxiangnew.csv not found")
        sys.exit(1)
    columns = [f"input{i + 1}" for i in range(21)] + [f"output{i + 1}" for i in range(27)]
    data = pd.read_csv('danxiangnew.csv', names=columns, header=None)
    data = data.apply(pd.to_numeric, errors='coerce').fillna(0)
    data_np = data.to_numpy(dtype=np.float32)
    n_used = min(1000, len(data_np))
    data_np = data_np[:n_used]
    print(f"  Loaded {len(data_np)} samples")
    scaler_X = StandardScaler()
    X_norm = scaler_X.fit_transform(data_np[:, :21])
    Y_3d = map_27_to_3d_grid(data_np[:, 21:])
    Y_3d_binary = (Y_3d > 0.5).astype(np.float32)
    print("Training forward model (50 epochs)...")
    forward_model = build_forward_model()
    forward_model.compile(optimizer=Adam(1e-3), loss='mse')
    forward_model.fit(Y_3d_binary, X_norm, epochs=50, batch_size=16,
                      validation_split=0.2, verbose=1)
    forward_model.save_weights("saved_models/forward_model_weights.h5")
    np.save("saved_models/X_data.npy", X_norm)
    with open("saved_models/scaler.pkl", 'wb') as f:
        pickle.dump(scaler_X, f)
    generator = build_improved_generator(use_ste=True)
    print("Data preparation completed")
    return X_norm, forward_model, generator

def load_or_create_generator():
    generator = build_improved_generator(use_ste=True)
    weights_path = "saved_models/generator_weights.h5"
    if os.path.exists(weights_path):
        try:
            if os.path.getsize(weights_path) > 1000:
                generator.load_weights(weights_path)
                print(f"Loaded generator weights from {weights_path}")
                return generator
            else:
                print("Weight file size too small, reinitialize")
        except Exception as e:
            print(f"Failed to load weights: {e}, reinitialize")
    print("Initialize new generator")
    return generator

def generate_binary_microstructures(size=10):
    print("\n" + "=" * 60)
    print(f"Generating {size}x{size}x{size} binary microstructures")
    print("=" * 60)
    with open("saved_models/scaler.pkl", 'rb') as f:
        scaler_X = pickle.load(f)
    if not os.path.exists('test.csv'):
        print("Warning: test.csv not found")
        return
    test_df = pd.read_csv('test.csv', header=None).fillna(0)
    target_curves = test_df.to_numpy(dtype=np.float32)
    generator = build_improved_generator(use_ste=True)
    if not os.path.exists("saved_models/generator_weights.h5"):
        print("Trained generator weights not found")
        return
    try:
        generator.load_weights("saved_models/generator_weights.h5")
        print("Generator loaded successfully")
    except Exception as e:
        print(f"Failed to load generator: {e}")
        return
    output_dir = f"microstructure_results_{size}x{size}x{size}"
    os.makedirs(output_dir, exist_ok=True)
    for i in range(min(len(target_curves), 10)):
        print(f"\nProcessing target {i + 1}/10")
        target_folder = os.path.join(output_dir, f"Target_{i + 1}")
        os.makedirs(target_folder, exist_ok=True)
        target_stress = target_curves[i]
        norm_target = scaler_X.transform(target_stress.reshape(1, -1))
        noise = np.random.normal(0, 1, (1, size, size, size, 1)).astype(np.float32)
        binary_structure = generator.predict([norm_target, noise], verbose=0)
        binary_structure = (binary_structure > 0.5).astype(np.int32)
        material_1_fraction = np.sum(binary_structure) / (size ** 3)
        material_0_fraction = 1 - material_1_fraction
        print(f"  Material 0 fraction: {material_0_fraction:.3f}")
        print(f"  Material 1 fraction: {material_1_fraction:.3f}")
        np.save(os.path.join(target_folder, f"Target_{i + 1}_microstructure.npy"), binary_structure)
    print(f"\nBinary microstructures saved to {output_dir}/")

if __name__ == "__main__":
    print("=" * 60)
    print("Improved GNDM Training System - Hard Binary Output")
    print("=" * 60)
    os.makedirs("saved_models", exist_ok=True)
    forward_model_path = "saved_models/forward_model_weights.h5"
    if not os.path.exists(forward_model_path):
        print("\nForward model not found, start training...")
        X_data, forward_model, generator = prepare_improved_data()
    else:
        print("\nLoading existing forward model...")
        X_data = np.load("saved_models/X_data.npy")
        forward_model = build_forward_model()
        forward_model.load_weights(forward_model_path)
        print("Forward model loaded successfully")
        generator = load_or_create_generator()
    start_epoch = 0
    progress_file = "saved_models/progress.txt"
    if os.path.exists(progress_file):
        with open(progress_file, 'r') as f:
            try:
                start_epoch = int(f.read().strip())
                if start_epoch >= 300:
                    start_epoch = 300
                print(f"Resume training from epoch {start_epoch}")
            except:
                start_epoch = 0
    target_epochs = 300
    stage_size = 5
    current_epoch = start_epoch
    if current_epoch >= target_epochs:
        print("\nTraining completed!")
        generate_binary_microstructures(size=10)
        generate_binary_microstructures(size=20)
        sys.exit(0)
    while current_epoch < target_epochs:
        remaining = target_epochs - current_epoch
        current_stage_size = min(stage_size, remaining)
        print("\n" + "=" * 50)
        print(f"Training stage: epoch {current_epoch} -> {current_epoch + current_stage_size}")
        print("=" * 50)
        try:
            new_epoch = train_improved_stage(
                generator, forward_model, X_data, current_epoch,
                stage_size=current_stage_size, input_size=3, lambda_binary=0.1
            )
            if new_epoch > current_epoch:
                current_epoch = new_epoch
                print(f"\nStage finished, progress: {current_epoch}/{target_epochs}")
                with open("saved_models/progress.txt", 'w') as f:
                    f.write(str(current_epoch))
                if current_epoch < target_epochs:
                    print("Stage finished, exit for process manager restart...")
                    sys.exit(0)
            else:
                print("Training failed")
                sys.exit(1)
        except Exception as e:
            print(f"Training error: {e}")
            import traceback
            traceback.print_exc()
            sys.exit(1)
    print("\nTraining completed!")
    generate_binary_microstructures(size=10)
    generate_binary_microstructures(size=20)
    sys.exit(0)
