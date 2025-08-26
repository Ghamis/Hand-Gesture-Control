# Hand Gesture Control (Camera Recording & Screenshots)

This project allows you to control your webcam recording and take screenshots using **hand gestures**.  
It uses **Python**, **OpenCV**, and **cvzone / Mediapipe** for hand tracking.

## Features
- ✊ **Fist** → Start/Stop recording
- ✌️ **Peace sign** → Pause/Resume recording
- 🖐️ **Open palm** → Take a screenshot
- On-screen status messages for clarity
- Cooldown system prevents accidental multiple triggers
- Saves:
  - Videos → `recordings/` folder
  - Screenshots → `screenshots/` folder

## Requirements
- Python 3.11
- Libraries: OpenCV, Mediapipe, cvzone

## Installation

1. Clone the repository:
```bash

cd Hand-Gesture-Control
