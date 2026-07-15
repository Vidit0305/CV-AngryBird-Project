from .utils import calculate_distance
from typing import List, Any

class GestureDetector:
    def __init__(self, pinch_threshold=0.04):
        self.pinch_threshold = pinch_threshold

    def get_pinch_distance(self, landmarks: List[Any]) -> float:
        """
        Calculate distance between thumb tip (id 4) and index tip (id 8) using normalized coordinates.
        """
        if not landmarks or len(landmarks) < 9:
            return float('inf')
        
        thumb_tip = (landmarks[4].x, landmarks[4].y)
        index_tip = (landmarks[8].x, landmarks[8].y)
        
        return calculate_distance(thumb_tip, index_tip)

    def is_pinching(self, landmarks: List[Any]) -> bool:
        """
        Determine if the user is pinching.
        """
        dist = self.get_pinch_distance(landmarks)
        return dist < self.pinch_threshold
