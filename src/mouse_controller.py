import pyautogui
from typing import Tuple
from .smoothing import ExponentialMovingAverage

class MouseController:
    def __init__(self, screen_width: int, screen_height: int, smoothing_factor: float = 0.3):
        # Disable PyAutoGUI fail-safe pause, but rely on corner fail-safe
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.0 # Make it as fast as possible for smooth tracking
        
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.smoother = ExponentialMovingAverage(alpha=smoothing_factor)
        
        self.is_mouse_down = False

    def move(self, x: float, y: float):
        """
        Move the mouse to the specified coordinates with smoothing.
        x and y should be screen coordinates.
        """
        # Clamp to screen size to prevent moving out of bounds
        x = max(0, min(self.screen_width - 1, x))
        y = max(0, min(self.screen_height - 1, y))
        
        smooth_x, smooth_y = self.smoother.update(x, y)
        
        try:
            pyautogui.moveTo(int(smooth_x), int(smooth_y))
        except pyautogui.FailSafeException:
            # Reached a corner, release mouse if held to prevent getting stuck dragging
            self.release()
            print("PyAutoGUI FailSafe triggered. Mouse released.")

    def press(self):
        """Simulate mouse left button press."""
        if not self.is_mouse_down:
            try:
                pyautogui.mouseDown(button='left')
                self.is_mouse_down = True
            except pyautogui.FailSafeException:
                pass

    def release(self):
        """Simulate mouse left button release."""
        if self.is_mouse_down:
            try:
                pyautogui.mouseUp(button='left')
                self.is_mouse_down = False
            except pyautogui.FailSafeException:
                pass
                
    def get_current_position(self) -> Tuple[int, int]:
        """Return the current mouse coordinates."""
        return pyautogui.position()
