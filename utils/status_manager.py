import cv2
from utils.logger import log_event
from utils.capture import capture_screenshot

class StatusManager:
    def __init__(self):
        self.status = "ALERT"
        self.status_color = (0, 255, 0) # Green by default
        
        # Session metrics
        self.blink_count = 0
        self.yawn_count = 0
        self.drowsy_event_count = 0
        
        # State tracking flags to prevent duplicate counting
        self.is_yawning = False
        self.is_drowsy = False
        
        # Eye closure tracker
        self.eye_closed_frames = 0
        
    def update(self, frame, ear, mar, lstm_prediction, EAR_THRESHOLD=0.20, MAR_THRESHOLD=0.60):
        """
        Update the state of the session based on metrics from the current frame.
        Returns whether driver drowsiness is detected.
        """
        # 1. Update Blink Detection
        if ear < EAR_THRESHOLD:
            self.eye_closed_frames += 1
        else:
            if self.eye_closed_frames > 2:
                self.blink_count += 1
            self.eye_closed_frames = 0
            
        cnn_lstm_alert = lstm_prediction > 0.70
        
        # Determine current frame state
        yawn_detected = mar > MAR_THRESHOLD
        drowsy_detected = self.eye_closed_frames > 20 or cnn_lstm_alert
        
        # 2. Update Status and Colors
        if drowsy_detected:
            self.status = "DROWSY"
            self.status_color = (0, 0, 255) # Red
        elif yawn_detected:
            self.status = "YAWNING"
            self.status_color = (0, 255, 255) # Yellow
        else:
            self.status = "ALERT"
            self.status_color = (0, 255, 0) # Green
            
        # 3. Yawn Transition Tracker
        if yawn_detected:
            if not self.is_yawning:
                self.is_yawning = True
                self.yawn_count += 1
                log_event("YAWNING")
        else:
            self.is_yawning = False
            
        # 4. Drowsiness Transition Tracker
        if drowsy_detected:
            if not self.is_drowsy:
                self.is_drowsy = True
                self.drowsy_event_count += 1
                log_event("DROWSY")
                capture_screenshot(frame)
        else:
            self.is_drowsy = False
            
        return drowsy_detected
        
    def draw_overlays(self, frame, ear, mar, lstm_prediction):
        """
        Draw Driver Status, Session Statistics, and EAR/MAR panels on the frame.
        """
        h, w, _ = frame.shape
        
        # --- DRIVER STATUS PANEL ---
        # Draw colored status box at bottom left
        box_y1 = h - 90
        box_y2 = h - 25
        cv2.rectangle(frame, (15, box_y1), (220, box_y2), self.status_color, -1)
        
        # Centered status text inside the box
        (text_w, text_h), _ = cv2.getTextSize(self.status, cv2.FONT_HERSHEY_SIMPLEX, 0.75, 2)
        text_x = 15 + (205 - text_w) // 2
        text_y = box_y1 + ((box_y2 - box_y1) + text_h) // 2
        cv2.putText(frame, self.status, (text_x, text_y), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (255, 255, 255), 2)
        
        # --- SESSION STATISTICS PANEL ---
        # Premium dark semi-transparent panel at top right
        overlay = frame.copy()
        panel_w = 230
        panel_h = 160
        cv2.rectangle(overlay, (w - panel_w - 15, 15), (w - 15, 15 + panel_h), (30, 30, 30), -1)
        cv2.addWeighted(overlay, 0.5, frame, 0.5, 0, frame)
        
        # Panel Title
        title_x = w - panel_w - 5
        cv2.putText(frame, "SESSION STATISTICS", (title_x, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 2)
        
        # Panel Stats
        cv2.putText(frame, f"Blinks: {self.blink_count}", (title_x, 65), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        cv2.putText(frame, f"Yawns: {self.yawn_count}", (title_x, 95), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        cv2.putText(frame, f"Drowsy Events: {self.drowsy_event_count}", (title_x, 125), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        cv2.putText(frame, f"Drowsy Score: {lstm_prediction:.2f}", (title_x, 155), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # --- TECHNICAL METRICS PANEL ---
        # Dark panel at top left for EAR and MAR
        tech_overlay = frame.copy()
        cv2.rectangle(tech_overlay, (15, 15), (180, 85), (20, 20, 20), -1)
        cv2.addWeighted(tech_overlay, 0.4, frame, 0.6, 0, frame)
        cv2.putText(frame, f"EAR: {ear:.2f}", (25, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)
        cv2.putText(frame, f"MAR: {mar:.2f}", (25, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)
