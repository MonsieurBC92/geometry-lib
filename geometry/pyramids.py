import math
from .square import Square
from .rectangle import Rectangle

class RightSquarePyramid:
    """
    Represents a pyramid with a square base and the apex above the center of the base.

    Provides volume and surface area calculations
    """
    def __init__(
        self,
        square: Square,
        height: float
    ):

        if not isinstance(square, Square):
            raise TypeError("square must be an instance of Square")

        if height <= 0:
            raise ValueError("Height must be positive")
            
        self.square = square
        self.height = height

    @property
    def slant_height(self) -> float:
        return math.sqrt(self.height**2 + (self.square.side**2 / 4))

    @property
    def lateral_edge(self) -> float:
        return math.sqrt(self.slant_height**2 + (self.square.side**2 / 4))
    
    @property
    def surface_area(self) -> float:
        return self.square.side**2 + (2 * self.square.side * self.slant_height)

    @property
    def volume(self) -> float:
        return self.square.side**2 * self.height * (1 / 3)

    def __str__(self) -> str:
        return (
            f"Right square pyramid height={self.height}, slant height={self.slant_height:.2f}, lateral edge={self.lateral_edge:.2f} | "
            f"Surface area={self.surface_area:.2f}, volume={self.volume:.2f}"
        )
    
class RightRectangularPyramid:
    """
    Represents a pyramid with a rectangular base and the apex above the center of the base.
    
    The opposing triangular faces are identical isosceles triangles.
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
    def slant_height_lengthwise(self) -> float:
        return math.sqrt(self.height**2 + (self.rectangle.width**2 / 4))

    @property
    def slant_height_widthwise(self) -> float:
        return math.sqrt(self.height**2 + (self.rectangle.length**2 / 4))

    @property
    def surface_area(self) -> float:
        """
        Key consideration: Pyramid has two pairs of matching triangles.
        The areas of the faces are dependent on the slant heights across the length and width
        """
        return (
            self.rectangle.length * self.rectangle.width +
            self.rectangle.length * self.slant_height_lengthwise +
            self.rectangle.width * self.slant_height_widthwise
        )
        
    @property
    def volume(self) -> float:
        return (1 / 3) * self.rectangle.length * self.rectangle.width * self.height

    def __str__(self) -> str:
        return (
            f"Right rectangular pyramid height={self.height:.2f}, slant height (lengthwise)= {self.slant_height_lengthwise:.2f} slant height (widthwise)= {self.slant_height_widthwise:.2f} | "
            f"Surface area= {self.surface_area:.2f}, volume={self.volume:.2f}"
        )                      
    
class JohnsonSquarePyramid:
    """
    Represents a pyramid with all 8 edges equal.

    It consists of 1 square base and 4 equilateral triangles.
    Provides volume and surface area calculations.
    """
    def __init__(
        self,
        square: Square
    ):

        if not isinstance(square, Square):
            raise TypeError("square must be an instance of Square")
            
        self.square = square

    @property
    def slant_height(self) -> float:
        return (math.sqrt(3) / 2) * self.square.side

    @property
    def height(self) -> float:
        return math.sqrt(self.slant_height**2 - (self.square.side**2 / 4))

    @property
    def surface_area(self) -> float:
        return self.square.side**2 * (1 + math.sqrt(3))

    @property
    def volume(self) -> float:
        return (1 / 3) * self.square.side**2 * self.height

    def __str__(self) -> str:
        return (
            f"Johnson Solid height={self.height:.2f}, slant height={self.slant_height:.2f} | "
            f"Surface area={self.surface_area:.2f} , volume={self.volume:.2f}"
        )

class RegularTetrahedron:
    """
    Represents a regular tetrahedron (triangular pyramid)
    defined by a single side length

    Provides surface area and volume calculations.
    """
    def __init__(self, side: float):

        if side <= 0:
            raise ValueError("Side length must be positive")
            
        self.side = side

    @property
    def surface_area(self) -> float:
        return self.side**2 * (math.sqrt(3))

    @property
    def volume(self) -> float:
        return (self.side**3) / (6 * math.sqrt(2))

    def __str__(self) -> str:
        return (
            f"Regular Tetrahedron of side={self.side:.2f} | "
            f"Surface area={self.surface_area:.2f}, volume={self.volume:.2f}"
        )