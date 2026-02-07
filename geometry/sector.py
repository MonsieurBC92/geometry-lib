from .circle import Circle

class Sector:
    """
    Provides the calculation for properties of a sector of a circle:
    arc length and area. Angles are in degrees.
    """
    def __init__(
        self,
        circle: Circle,
        angle: float
    ):
        if not isinstance(circle, Circle):
            raise TypeError("circle must be an instance of Circle")
            
        if angle <= 0:
            raise ValueError("Angle must be positive")

        self.circle = circle
        self.angle = angle

    @property
    def radius(self) -> float:
        return self.circle.radius

    
    def arc_length(self) -> float:
        return self.circle.arc_length(self.angle)

    def area(self) -> float:
        return self.circle.area_sector(self.angle)

    def __str__(self) -> str:
        return (
            f"Sector(radius={self.circle.radius}, angle={self.angle}\u00b0) | "
            f"Arc={self.arc_length():.2f}, Area={self.area():.2f}"
        )