import utils.keras_patch
import tensorflow as tf
import numpy as np
import cv2
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = PROJECT_ROOT / "models" / "mobilenet_saved"

cnn_model = tf.saved_model.load(str(MODEL_PATH))
cnn_signature = cnn_model.signatures["serving_default"]


def extract_features(frame):

    img = cv2.resize(
        frame,
        (224, 224)
    )

    img = img.astype("float32")

    img = img / 255.0

    img = np.expand_dims(
        img,
        axis=0
    )

    feature = cnn_signature(input_layer=tf.constant(img))["output_0"]

    return feature[0].numpy()