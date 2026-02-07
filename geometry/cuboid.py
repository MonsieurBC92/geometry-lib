from .rectangle import Rectangle

class Cuboid:
    """
    Represents the 3D geometric cuboid shape.
    Provides volume and surface area calculations.
    """
    def __init__(
        self,
        rectangle: Rectangle,
        height: float
    ):
        
        if not isinstance(rectangle, Rectangle):
            raise TypeError("rectangle must be an instance of Rectangle")

        if height <= 0:
            raise ValueError("Height must be positive")
            
        self.rectangle = rectangle
        self.height = height

    @property
    def length(self) -> float:
        return self.rectangle.length

    @property
    def width(self) -> float:
        return self.rectangle.width

    @property
    def volume(self) -> float:
        return self.rectangle.area * self.height

    @property
    def surface_area(self) -> float:
        side_1 = self.rectangle.area * 2
        side_2 = (self.rectangle.length * self.height) * 2
        side_3 = (self.rectangle.width * self.height) * 2

        return (
            side_1 + side_2 + side_3
        ) 
        
    def __str__(self) -> str:
        return (
            f"Cuboid | Surface area={self.surface_area:.2f}, Volume={self.volume:.2f}"
        )