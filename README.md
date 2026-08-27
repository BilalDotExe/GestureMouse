# GestureMouse

This is a small hobby project i made that uses your webcam to control the mouse with hand gestures. It tracks one hand in real time with MediaPipe, moves the cursor based on hand position, and performs mouse actions from simple pinch gestures.

## Description

The app opens a webcam feed, detects your hand landmarks, smooths the tracking data, and maps that movement to your desktop cursor. It also shows a visual overlay so you can see the detected hand skeleton while using it.

Current gesture support:

- Thumb + index finger pinch: left click
- Two quick thumb + index pinches: double click
- Thumb + middle finger pinch: right click
- Hold thumb + index pinch briefly: click and drag

## Prerequisites

Before setting it up, make sure you have:

- Python 3.10 or newer
- A webcam
- A Windows desktop session with mouse access
- The MediaPipe hand model file saved as `models/hand_landmarker.task`

## Setup

1. Create a virtual environment:

```powershell
py -m venv venv
```

2. Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

4. Download the MediaPipe hand landmark model:

```powershell
New-Item -ItemType Directory -Force models
Invoke-WebRequest `
  -Uri "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task" `
  -OutFile "models/hand_landmarker.task"
```

## How To Run

Start the program with:

```powershell
python main.py
```

This opens a window named `Gesture Mouse` and starts webcam-based hand tracking.

## How To Use

- Move: move your hand to move the cursor
- Click: pinch your thumb and index finger, then release
- Double click: do two quick thumb+index pinches
- Right click: pinch your thumb and middle finger
- Drag: hold the thumb+index pinch for a moment, move your hand, then release

Keyboard controls:

- Press `V` to toggle the camera view
- Press `Q` to quit

## Notes

- The app currently uses `cv2.VideoCapture(1)` in [main.py](/C:/Users/bilal/Desktop/hand%20mouse/main.py:37). If your webcam does not open, change it to `cv2.VideoCapture(0)`.
- Tracking sensitivity, smoothing, click timing, and cursor mapping can be adjusted in [config.py](/C:/Users/bilal/Desktop/hand%20mouse/config.py:1).
