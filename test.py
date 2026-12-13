import importlib
from pathlib import Path

tf = importlib.import_module("tensorflow")

PROJECT_ROOT = Path(__file__).resolve().parent
MODEL_DIR = PROJECT_ROOT / "models"

print("Loading CNN...")

cnn = tf.saved_model.load(str(MODEL_DIR / "mobilenet_saved"))
cnn_output = cnn.signatures["serving_default"](
    input_layer=tf.zeros((1, 224, 224, 3), dtype=tf.float32)
)["output_0"]
if cnn_output.shape != (1, 1280):
    raise ValueError(f"Unexpected CNN output shape: {cnn_output.shape}")

print(f"CNN loaded and inference passed: {cnn_output.shape}")

print("Loading LSTM...")

lstm = tf.saved_model.load(str(MODEL_DIR / "drowsiness_saved"))
lstm_output = lstm.signatures["serving_default"](
    input_layer_1=tf.zeros((1, 15, 1280), dtype=tf.float32)
)["output_0"]
if lstm_output.shape != (1, 1):
    raise ValueError(f"Unexpected LSTM output shape: {lstm_output.shape}")

print(f"LSTM loaded and inference passed: {lstm_output.shape}")