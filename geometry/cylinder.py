import math
from .circle import Circle

class Cylinder:
    """
    Represents a 3D cylinder with top and bottom areas defined by circles of given radii.

    Provides volume and surface area calculations
    for both open and closed cylinders.
    """
    def __init__(
        self,
        circle: Circle,
        height: float,
        closed: bool =True
    ):
        if height <= 0:
            raise ValueError("Height must be positive")

        if not isinstance(circle, Circle):
            raise TypeError("circle must be a Circle instance")

        self.circle = circle
        self.height = height
        self.closed = closed

    @property
    def radius(self) -> float:
        return self.circle.radius
    
    @property
    def surface_area(self) -> float:
        """
        Surface area of cylinder (open or closed)
        """
        if not self.closed:
            return self.circle.area + 2 * math.pi * self.circle.radius * self.height
        else:
            return 2*(self.circle.area) + 2 * math.pi * self.circle.radius * self.height

    @property
    def volume(self) -> float:
        return self.circle.area * self.height

    def __str__(self) -> str:
        state = "closed" if self.closed else "open"
        
        return (
            f"{state} cylinder(radius={self.circle.radius}, height={self.height}) | "
            f"Volume={self.volume:.2f}, Surface Area={self.surface_area:.2f}"
        )   