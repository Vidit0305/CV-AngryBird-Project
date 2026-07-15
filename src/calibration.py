from typing import Optional, Tuple

class Calibration:
    def __init__(self):
        self.slingshot_pos: Optional[Tuple[float, float]] = None
        self.is_calibrating: bool = False

    def start_calibration(self):
        """Enable calibration mode."""
        self.is_calibrating = True
        print("Calibration started. Please move your hand to the slingshot position and pinch.")

    def set_reference_point(self, x: float, y: float):
        """Set the slingshot reference coordinates."""
        if self.is_calibrating:
            self.slingshot_pos = (x, y)
            self.is_calibrating = False
            print(f"Calibration successful. Slingshot set at: ({x}, {y})")

    def reset(self):
        """Reset the calibration."""
        self.slingshot_pos = None
        self.is_calibrating = False
        print("Calibration reset.")

    def get_reference(self) -> Optional[Tuple[float, float]]:
        return self.slingshot_pos
