import math

def distance(x1, y1, x2, y2):
    """
    Purpose: Calculates the distance between two 2D points.
    Inputs: x1, y1 (Point 1), x2, y2 (Point 2)
    Outputs: Float distance between the two points.
    """
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def calculate_angle(x1, y1, x2, y2):
    """
    Purpose: Calculates the angle in radians pointing from (x1,y1) to (x2,y2).
    Inputs: x1, y1 (Start Point), x2, y2 (Target Point)
    Outputs: Float angle in radians.
    """
    dx = x2 - x1
    dy = y2 - y1
    # math.atan2 automatically handles the signs of dx and dy to give the correct quadrant angle
    return math.atan2(dy, dx)
