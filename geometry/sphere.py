import math
from .circle import Circle

class Sphere:
    """
    Represents the 3D sphere shape defined by a radius.
    
    Provides volume and surface area calculations.
    """
    def __init__(self, circle: Circle):
        
        if not isinstance(circle, Circle):
            raise TypeError("circle must be an instance of Circle")
            
        self.circle = circle

    @property
    def radius(self) -> float:
        return self.circle.radius

    @property
    def surface_area(self) -> float:
        return 4 * math.pi * self.circle.radius**2

    @property
    def volume(self) -> float:
        return (4 / 3) * math.pi * self.circle.radius**3

    def __str__(self) -> str:
        return (
            f"Sphere of radius={self.circle.radius} | "
            f"volume={self.volume:.2f}, surface area={self.surface_area:.2f}"
        )