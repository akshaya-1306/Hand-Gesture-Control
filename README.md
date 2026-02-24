# Hand Gesture Controller

This project uses OpenCV and MediaPipe to detect hand gestures and map them to keyboard inputs using PyAutoGUI. It was designed as a controller for games like Temple Run.

Files
- `main.py`: Main script that reads the webcam, detects hand landmarks using MediaPipe, and sends keyboard events.
- `control/`: (existing) helper modules (inspect for details).

Setup
1. Create and activate a Python virtual environment.

   python3 -m venv .venv
   source .venv/bin/activate

2. Install dependencies:

   pip install -r requirements.txt

Run

   python main.py

Notes
- On macOS you may need to grant camera and accessibility permissions for screen control (PyAutoGUI) and the terminal to control your computer.
- The script expects a webcam at index 0.
