import math
from .circle import Circle

class Cone:
    """
    Provides a right circular cone.
    
    Provides volume and surface area calculations
    for both open and closed cones.
    """
    def __init__(
        self,
        circle: Circle,
        height: float,
        closed: bool=True
    ):
        if height <= 0:
            raise ValueError("Height must be positive")

        if not isinstance(circle, Circle):
            raise TypeError("circle must be a Circle instance")

        self.circle = circle
        self.height = height
        self.closed = closed

    @property
    def slant_height(self) -> float:
        return math.sqrt(self.height**2 + self.circle.radius**2)
    
    @property
    def surface_area(self) -> float:
        """
        Surface are of the cone.

        Includes the base if the cone is closed,
        Otherwise, it returns only the lateral surface area.
        """
        if self.closed:
            return (math.pi * self.circle.radius) * (self.circle.radius + self.slant_height)
            
        return math.pi * self.circle.radius * self.slant_height

    @property
    def radius(self) -> float:
        return self.circle.radius
    
    @property
    def volume(self) -> float:
        return (math.pi * self.circle.radius**2 *self.height) / 3

    def __str__(self) -> str:
        state = "closed" if self.closed else "open"

        return (
            f"{state} Cone(radius={self.circle.radius}, height={self.height}, slant height={self.slant_height:.2f}) | "
            f"volume={self.volume:.2f}, surface area={self.surface_area:.2f}"
        )