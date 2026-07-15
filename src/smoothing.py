class ExponentialMovingAverage:
    def __init__(self, alpha: float = 0.5):
        """
        Initialize the EMA filter.
        
        Args:
            alpha: Smoothing factor between 0.0 and 1.0. 
                   Lower alpha means more smoothing (less jitter, more latency).
        """
        self.alpha = max(0.0, min(1.0, alpha))
        self.last_x = None
        self.last_y = None

    def update(self, x: float, y: float) -> tuple[float, float]:
        """
        Update the filter with new coordinates.
        """
        if self.last_x is None or self.last_y is None:
            self.last_x = x
            self.last_y = y
            return x, y

        smooth_x = (self.alpha * x) + ((1 - self.alpha) * self.last_x)
        smooth_y = (self.alpha * y) + ((1 - self.alpha) * self.last_y)

        self.last_x = smooth_x
        self.last_y = smooth_y

        return smooth_x, smooth_y

    def reset(self):
        """Reset the filter state."""
        self.last_x = None
        self.last_y = None
