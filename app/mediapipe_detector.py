import mediapipe as mp

mp_face_mesh = mp.solutions.face_mesh


class FaceMeshDetector:
    def __init__(self):
        self.detector = mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5,
        )

    def detect(self, frame_rgb):
        return self.detector.process(frame_rgb)