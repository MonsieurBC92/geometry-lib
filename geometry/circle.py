import math

class Circle:
    """
    Represents a circle defined by a radius.

    Provides circumference, area, arc length, and sector area calculations.
    Angles are in degrees.
    """
    def __init__(self, radius: float):
        if radius <= 0:
            raise ValueError("Radius must be positive")
        self.radius = radius

    @property
    def circumference(self) -> float:
        return 2 * math.pi * self.radius

    @property
    def area(self) -> float:
        return math.pi * self.radius**2

    def arc_length(self, angle: float) -> float:
        if angle <= 0:
            raise ValueError('angle cannot be zero or a negative number')
        return (angle / 360) * 2 * math.pi * self.radius

    def area_sector(self, angle: float) -> float:
        if angle <= 0:
            raise ValueError('Angle cannot be zero or a negative number')
        return (angle / 360) * math.pi * self.radius**2

    def __str__(self) -> str:
        return (
            f"Circle(radius={self.radius}) | "
            f"Circumference={self.circumference:.2f}, "
            f"Area={self.area:.2f}"
        )