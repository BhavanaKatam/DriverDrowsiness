import utils.keras_patch
import tensorflow as tf
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent

print("Loading CNN...")

cnn = tf.saved_model.load(str(PROJECT_ROOT / "models" / "mobilenet_saved"))

print("CNN Loaded")

print("Loading LSTM...")

lstm = tf.saved_model.load(str(PROJECT_ROOT / "models" / "drowsiness_saved"))

print("LSTM Loaded")