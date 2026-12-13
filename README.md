# Driver Drowsiness Detection System 🚗💤

An advanced, real-time driver drowsiness detection application that uses computer vision and deep learning to monitor driver states and trigger instant alerts to prevent accidents.

---

## 🌟 Key Features

- **Multi-Modal Drowsiness Detection**:
  - **Eye Aspect Ratio (EAR)**: Monitors eye closure frames to detect blinking and prolonged eye closures.
  - **Mouth Aspect Ratio (MAR)**: Calculates lip distance to detect yawns.
  - **CNN-LSTM Temporal Model**: Uses a MobileNet feature extractor and a sequence-based LSTM network to output a continuous drowsiness probability score based on recent frames.
- **Dynamic Heads-Up Display (HUD)**:
  - **Driver Status Panel**: Displays a color-coded status box reflecting the driver's current condition:
    - 🟢 **ALERT**: Driver is awake and attentive.
    - 🟡 **YAWNING**: Driver is yawning (yellow indicator).
    - 🔴 **DROWSY**: Driver is sleeping or highly drowsy (red indicator).
  - **Session Statistics Panel**: Shows live session statistics including total blinks, total yawns, total drowsy events, and the current LSTM score.
  - **Technical Metrics Panel**: Overlays real-time EAR and MAR indicators.
- **Safety & Logging Infrastructure**:
  - **Asynchronous Audio Alarms**: Plays a loud pulsing beep via `pygame.mixer` instantly when drowsiness or yawning is detected.
  - **Automated Screenshot Capture**: Captures and saves a `.jpg` screenshot of the driver during the onset of any new drowsiness event into a `captures/` folder.
  - **CSV Event Logger**: Appends timestamped transitions to `logs/events.csv` for session analytics.

---

## 📁 Project Structure

```
DriverDrowsiness/
├── main.py                    # Main application entry point
├── test.py                    # Script to verify model loading and inference
├── requirements.txt           # Project dependencies
├── app/
│   ├── mediapipe_detector.py  # MediaPipe FaceMesh process wrapper
│   └── webcam.py              # OpenCV camera stream initializer
├── models/
│   ├── drowsiness_saved/       # TensorFlow-compatible exported LSTM model
│   └── mobilenet_saved/        # TensorFlow-compatible exported CNN model
├── sounds/
│   └── alarms.wav             # Pulse audio alarm file
└── utils/
    ├── alert_manager.py       # Asynchronous pygame sound player
    ├── capture.py             # Drowsy event screenshot saver
    ├── ear.py                 # Eye Aspect Ratio calculation formula
    ├── feature_extractor.py   # MobileNet feature preprocessing and extraction
    ├── landmarks.py           # FaceMesh index definition lists
    ├── logger.py              # CSV session logs writer
    ├── mar.py                 # Mouth Aspect Ratio calculation formula
    └── status_manager.py      # HUD layout compiler and session counters
```

---

## 🚀 Getting Started

### 1. Environment Setup

It is highly recommended to run this project inside a virtual environment using Python 3.11.

```bash
# Create a virtual environment
py -3.11 -m venv venv

# Activate the virtual environment
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On Linux/macOS:
source venv/bin/activate

# Install the required packages
python -m pip install --upgrade pip setuptools wheel
python -m pip install --no-cache-dir -r requirements.txt
```

### 2. Verify the Models

Run the diagnostics script to load both exported models and verify their inference output shapes:

```bash
python test.py
```

### 3. Run the Detector

Launch the real-time application:

```bash
python main.py
```
- Press **`q`** inside the webcam display window to safely close the application.

---

## 📊 Event Logs & Screenshots

- **Logs**: Session transitions are written to `logs/events.csv` in the format:
  ```csv
  timestamp,event
  2026-06-01 18:15:42,YAWNING
  2026-06-01 18:16:15,DROWSY
  ```
- **Captures**: Screenshots taken on drowsy events are saved to `captures/` with the filename format `YYYYMMDD_HHMMSS.jpg`.
