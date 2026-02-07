import math
from .circle import Circle
from .sphere import Sphere

class Hemisphere(Sphere):
    """
    Represents a hemisphere (half of a sphere).
    
    Provides volume and surface area calculations
    for solid and hollow hemispheres.
    """
    def __init__(
        self,
        circle: Circle,
        closed: bool=True
    ):

        if not isinstance(circle, Circle):
            raise TypeError("circle must be an instance of Circle")
            
        super().__init__(circle)
        self.closed = closed

    @property
    def radius(self) -> float:
        return self.circle.radius
    
    @property
    def surface_area(self) -> float:
        if self.closed:
            return 3 * math.pi * self.circle.radius**2

        return 2 * math.pi * self.circle.radius**2

    @property
    def volume(self) -> float:
        return (2 / 3) * math.pi * self.circle.radius**3
        
    def __str__(self) -> str:
        state = "Solid" if self.closed else "Hollow"
        return (
            f"{state} hemisphere with radius={self.circle.radius} | "
            f"volume={self.volume:.2f}, surface area ={self.surface_area:.2f}"
        )