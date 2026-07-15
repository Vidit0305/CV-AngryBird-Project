import dataclasses
from typing import Tuple

@dataclasses.dataclass
class Config:
    """Configuration constants for the gesture controlled application."""
    # Camera Settings
    CAMERA_INDEX: int = 0
    CAMERA_WIDTH: int = 9999
    CAMERA_HEIGHT: int = 9999
    TARGET_FPS: int = 60

    # Hand Tracking Settings
    MIN_DETECTION_CONFIDENCE: float = 0.5
    MIN_TRACKING_CONFIDENCE: float = 0.4
    MAX_NUM_HANDS: int = 1

    # Gesture Settings
    # Threshold for distance between thumb tip and index tip (normalized coords)
    PINCH_DISTANCE_THRESHOLD: float = 0.04 

    # Mouse Control Settings
    # Smoothing factor (alpha) for Exponential Moving Average (0.0 to 1.0)
    # Lower is smoother but lags. Higher is more responsive but jittery.
    MOUSE_SMOOTHING_FACTOR: float = 0.85 
    
    # Visualization Colors (B, G, R)
    COLOR_TEXT: Tuple[int, int, int] = (255, 255, 255)       # White
    COLOR_TEXT_BG: Tuple[int, int, int] = (0, 0, 0)          # Black
    COLOR_LANDMARK: Tuple[int, int, int] = (255, 0, 0)       # Blue
    COLOR_PINCH: Tuple[int, int, int] = (0, 0, 255)          # Red
    COLOR_CURSOR: Tuple[int, int, int] = (0, 255, 255)       # Yellow
    COLOR_BOUNDING_BOX: Tuple[int, int, int] = (0, 255, 0)   # Green
    
    # Active Frame Area
    # Defines a smaller box within the webcam frame to map to the full screen.
    # This prevents the user from needing to move their hand to the extreme edges.
    # Decreasing this value makes the active area larger, which DECREASES sensitivity.
    FRAME_REDUCTION: int = 0

config = Config()
