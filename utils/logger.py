import os
import csv
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

def log_event(event_name):
    """
    Log an event to logs/events.csv with formatting:
    timestamp,event
    """
    log_dir = PROJECT_ROOT / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    
    file_path = log_dir / "events.csv"
    file_exists = os.path.exists(file_path)
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(file_path, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "event"])
        writer.writerow([timestamp, event_name])
