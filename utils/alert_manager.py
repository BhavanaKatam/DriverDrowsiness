import pygame
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Initialize pygame mixer safely
try:
    pygame.mixer.init()
    mixer_ready = True
except Exception as e:
    print(f"Warning: Pygame audio mixer could not be initialized: {e}")
    mixer_ready = False

alarm_sound = None
if mixer_ready:
    sound_path = PROJECT_ROOT / "sounds" / "alarms.wav"
    if os.path.exists(sound_path):
        try:
            alarm_sound = pygame.mixer.Sound(sound_path)
        except Exception as e:
            print(f"Error loading alarm sound: {e}")
            alarm_sound = None
    else:
        print(f"Warning: Alarm sound file not found at {sound_path}")

def play_alarm():
    """
    Play the alarm sound asynchronously using pygame.mixer.
    Avoids overlapping playbacks if the alarm is already active.
    """
    if alarm_sound is None:
        return

    try:
        # Check if the mixer is busy playing sound
        if not pygame.mixer.get_busy():
            alarm_sound.play()
    except Exception as e:
        print(f"Error playing sound: {e}")