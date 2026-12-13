import os
import cv2
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

def capture_screenshot(frame):
    """
    Save the current frame as a screenshot to captures/ folder.
    Filename format: YYYYMMDD_HHMMSS.jpg
    """
    capture_dir = PROJECT_ROOT / "captures"
    capture_dir.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = capture_dir / f"{timestamp}.jpg"
    
    # Save the frame
    cv2.imwrite(filename, frame)
