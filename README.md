# AI Gesture Controlled Angry Birds

An interactive computer vision project that allows you to play Angry Birds in your browser using hand gestures, without touching a physical mouse. The project uses MediaPipe for hand tracking and PyAutoGUI for mouse control.

## 🎯 Project Overview

This application turns your hand into a virtual mouse. By simply moving your hand in front of the webcam and performing a pinch gesture, you can simulate left-clicking and dragging. This makes it perfect for slingshot-based games like Angry Birds.

## ✨ Features

- **Real-time Hand Tracking**: Utilizes Google's MediaPipe for highly accurate, 21-point hand landmark detection.
- **Gesture Control**: 
  - **Open Palm**: Move the mouse around without clicking (hover).
  - **Pinch (Thumb + Index)**: Simulates holding down the left mouse button. Move while pinching to drag the slingshot.
  - **Release Pinch**: Simulates releasing the left mouse button, launching the bird.
- **Smooth Cursor Movement**: Implements an Exponential Moving Average (EMA) filter to ensure jitter-free cursor movement.
- **Fail-Safes**: Automatically releases the mouse button if the hand is lost from the camera view, preventing accidental drags.
- **Calibration Mode**: Press 'C' to save a reference point for the slingshot (useful for consistent gameplay).

## 📂 Folder Structure

```
GestureAngryBird/
├── main.py                 # Main execution script
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── config.py               # Global configuration constants
├── src/                    # Source code modules
│   ├── camera.py           # Webcam handling
│   ├── hand_detector.py    # MediaPipe hand tracking wrapper
│   ├── gesture_detector.py # Gesture classification logic
│   ├── mouse_controller.py # OS-level mouse control via PyAutoGUI
│   ├── calibration.py      # Calibration state logic
│   ├── smoothing.py        # Coordinate smoothing (EMA filter)
│   ├── utils.py            # Math and mapping utilities
│   └── fps.py              # Frames-per-second calculator
├── models/                 # Directory for future ML models
├── assets/                 # Directory for images/assets
├── screenshots/            # Directory for demo screenshots
└── logs/                   # Directory for application logs
```

## 🛠️ Installation

1. **Clone or Download** the project to your local machine.
2. **Ensure Python 3.11+** is installed.
3. (Optional but recommended) Create a virtual environment.
4. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 How It Works & Usage

1. Open a browser and navigate to a playable version of Angry Birds.
2. Run the application from your terminal:
   ```bash
   python main.py
   ```
3. A webcam window will appear. Step back slightly so your hand is clearly visible.
4. An inner rectangle (yellow bounding box) is drawn on the camera feed. Moving your index finger within this box maps to your entire computer screen.
5. **Move**: Move your open hand to move the cursor.
6. **Drag**: Bring your thumb and index finger together (Pinch) to click and grab the slingshot. Move your hand to stretch it.
7. **Shoot**: Open your fingers to release the slingshot and launch the bird!

### Keyboard Shortcuts (While OpenCV Window is Active)

- `Q`: Quit the application
- `C`: Start Calibration mode
- `R`: Reset Calibration
- `H`: Toggle Hand Landmarks visualization
- `F`: Toggle FPS display

## 🔮 Future Improvements

- Support for multiple gestures (e.g., peace sign for special bird abilities).
- Integration of a custom CNN for more robust pinch confidence.
- Adding a GUI for adjusting smoothing and sensitivity settings on the fly.
- Auto-calibration based on the game's actual UI detection using OpenCV template matching.

## 📄 License

This project is open-source and available under the MIT License.
