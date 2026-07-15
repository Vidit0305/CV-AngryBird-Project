import math
from typing import Tuple

def calculate_distance(point1: Tuple[float, float], point2: Tuple[float, float]) -> float:
    """
    Calculate Euclidean distance between two points.
    
    Args:
        point1: Tuple of (x, y) coordinates.
        point2: Tuple of (x, y) coordinates.
        
    Returns:
        float: Distance between the points.
    """
    return math.hypot(point2[0] - point1[0], point2[1] - point1[1])

def map_value(value: float, in_min: float, in_max: float, out_min: float, out_max: float) -> float:
    """
    Map a value from one range to another.
    """
    # Constrain value to input range
    value = max(in_min, min(in_max, value))
    
    # Map
    in_span = in_max - in_min
    out_span = out_max - out_min
    
    if in_span == 0:
        return out_min
        
    value_scaled = float(value - in_min) / float(in_span)
    return out_min + (value_scaled * out_span)
