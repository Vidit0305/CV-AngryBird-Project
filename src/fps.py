import time

class FPS:
    def __init__(self):
        self.p_time = 0
        self.fps = 0

    def update(self) -> int:
        """Calculate and return the current FPS."""
        c_time = time.time()
        # Avoid division by zero
        if c_time - self.p_time > 0:
            self.fps = int(1 / (c_time - self.p_time))
        self.p_time = c_time
        return self.fps
