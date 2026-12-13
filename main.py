import utils.keras_patch
import cv2
import numpy as np
import tensorflow as tf
from pathlib import Path
from utils.alert_manager import play_alarm

from utils.feature_extractor import extract_features
from app.webcam import get_camera
from app.mediapipe_detector import FaceMeshDetector

from utils.landmarks import (
    LEFT_EYE,
    RIGHT_EYE,
    MOUTH
)

from utils.ear import calculate_ear
from utils.mar import calculate_mar
from utils.status_manager import StatusManager


EAR_THRESHOLD = 0.20
MAR_THRESHOLD = 0.60
PROJECT_ROOT = Path(__file__).resolve().parent

cap = get_camera()
detector = FaceMeshDetector()

lstm_model = tf.saved_model.load(
    str(PROJECT_ROOT / "models" / "drowsiness_saved")
)
lstm_signature = lstm_model.signatures["serving_default"]

FRAME_SEQUENCE = []
SEQUENCE_LENGTH = 15

# Instantiate the Status Manager to track state and handle drawing
status_manager = StatusManager()

while True:

    success, frame = cap.read()

    if not success:
        break

    rgb = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    results = detector.detect(rgb)

    lstm_prediction = 0.0
    ear = 0.0
    mar = 0.0

    if results.multi_face_landmarks:

        face = results.multi_face_landmarks[0]

        h, w, _ = frame.shape

        landmarks = []

        for lm in face.landmark:

            x = int(lm.x * w)
            y = int(lm.y * h)

            landmarks.append((x, y))

        left_eye = [landmarks[i] for i in LEFT_EYE]
        right_eye = [landmarks[i] for i in RIGHT_EYE]
        mouth = [landmarks[i] for i in MOUTH]

        left_ear = calculate_ear(left_eye)
        right_ear = calculate_ear(right_eye)

        ear = (left_ear + right_ear) / 2.0

        mar = calculate_mar(mouth)

        # CNN Feature Extraction
        feature = extract_features(frame)

        FRAME_SEQUENCE.append(feature)

        if len(FRAME_SEQUENCE) > SEQUENCE_LENGTH:
            FRAME_SEQUENCE.pop(0)

        if len(FRAME_SEQUENCE) == SEQUENCE_LENGTH:

            sequence = np.array(FRAME_SEQUENCE)

            sequence = np.expand_dims(
                sequence,
                axis=0
            )

            lstm_prediction = float(
                lstm_signature(
                    input_layer_1=tf.constant(sequence)
                )["output_0"].numpy()[0][0]
            )

        # Update manager state (calculates blinks, yawns, and drowsy events)
        drowsy_detected = status_manager.update(
            frame, ear, mar, lstm_prediction,
            EAR_THRESHOLD=EAR_THRESHOLD,
            MAR_THRESHOLD=MAR_THRESHOLD
        )

        # Display screen overlays for alerts
        if status_manager.eye_closed_frames > 20:
            cv2.putText(
                frame,
                "DROWSINESS ALERT!",
                (150, 150),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                3
            )

        if mar > MAR_THRESHOLD:
            cv2.putText(
                frame,
                "YAWNING DETECTED!",
                (150, 200),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                3
            )

        if drowsy_detected or mar > MAR_THRESHOLD:
            play_alarm()
            cv2.putText(
                frame,
                "DRIVER DROWSY!",
                (150, 250),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                3
            )

    # Draw GUI Panels (Driver Status Panel and Statistics Panel)
    status_manager.draw_overlays(frame, ear, mar, lstm_prediction)

    cv2.imshow(
        "Driver Drowsiness Detection",
        frame
    )

    key = cv2.waitKey(1)

    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()