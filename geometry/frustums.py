import math
from .circle import Circle
from .square import Square
from .rectangle import Rectangle


class ConicalFrustum:
    """
    Represents a right circular conical frustum.

    Defined by two circular bases of different radii and a vertical height.
    Provides surface area and volume calculations.
    """
    def __init__(
        self,
        circle_larger: Circle,
        circle_smaller: Circle,
        height: float
    ):
        if not isinstance(circle_larger, Circle) or not isinstance(circle_smaller, Circle):
            raise TypeError("larger circle and smaller circle must be instances of Circle")

        if height <= 0:
            raise ValueError("Height must be positive")

        if circle_smaller.radius >= circle_larger.radius:
            raise ValueError("circle_larger radius must be greater than circle_smaller radius")
            
        self.circle_larger = circle_larger
        self.circle_smaller = circle_smaller
        self.height = height

    @property
    def slant_height(self) -> float:
        return math.sqrt((self.circle_larger.radius - self.circle_smaller.radius)**2 + self.height**2)

    @property
    def curved_surface_area(self) -> float:
        """
        Curved (lateral) surface area of the frustum, excluding the bases.
        """
        return math.pi * self.slant_height * (self.circle_larger.radius + self.circle_smaller.radius)

    @property
    def surface_area(self) -> float:
        """
        Total surface area, including curved (lateral) surface area and top and lower surfaces.
        Assumes the frustum is closed.
        """
        return (
            self.curved_surface_area + (math.pi * self.circle_larger.radius**2) + 
            (math.pi * self.circle_smaller.radius**2)
        )

    @property
    def volume(self) -> float:
        return (
            ((1 / 3) * math.pi * self.height) *
            (self.circle_larger.radius**2 + self.circle_smaller.radius**2 + (self.circle_larger.radius * self.circle_smaller.radius))
        )

    def __str__(self) -> str:
        return (
            f"Conical frustum R={self.circle_larger.radius:.2f}, r={self.circle_smaller.radius:.2f}, height={self.height:.2f}, slant height={self.slant_height:.2f} | "
            f"Curved surface area={self.curved_surface_area:.2f}, surface area={self.surface_area:.2f}, volume={self.volume:.2f}"
        )
    
class SquarePyramidFrustum:
    """
    Represent a right square pyramid frustum.

    Defined by two square bases of different sides and a vertical height.
    Provides surface area and volume calculations
    """
    def __init__(
        self,
        side_lower: Square,
        side_upper: Square,
        height: float
    ):
        if not isinstance(side_lower, Square) or not isinstance(side_upper, Square):
            raise TypeError("lower square and upper square must be instances of Square")

        if height <= 0:
            raise ValueError("Height must be positive")
            
        self.side_lower = side_lower
        self.side_upper = side_upper
        self.height = height

    @property
    def slant_height(self):
        return math.sqrt(self.height**2 + ((self.side_lower.side - self.side_upper.side) / 2)**2)

    @property
    def lateral_surface_area(self) -> float:
        """
        The area of each face of the pyramid is a trapezoid (excluding the bases).
        """
        return 2 * self.slant_height * (self.side_lower.side + self.side_upper.side)

    @property
    def surface_area(self) -> float:
        """
        The sum of the lateral surface area and the top and bottom faces.
        Assumes the frustum is closed.
        """
        return self.lateral_surface_area + self.side_lower.area + self.side_upper.area

    @property
    def volume(self) -> float:
        """
        The root of the product of the areas of the base areas represents their geometric means
        """
        return ((1 / 3) * self.height) * (self.side_lower.area + self.side_upper.area + (math.sqrt(self.side_lower.area * self.side_upper.area)))

    def __str__(self) -> str:
        return (
            f"Square pyramid frustrum S={self.side_lower.side:.2f}, s={self.side_upper.side:.2f}, height={self.height:.2f}, slant height={self.slant_height:.2f} | "
            f"Lateral surface area={self.lateral_surface_area:.2f}, surface area={self.surface_area:.2f}, volume={self.volume:.2f}"
        )
    
class RectangularPyramidFrustum:
    """
    Represent a right rectangular pyramid frustum.

    Defined by two rectangular bases of different dimensions (length and width) and a vertical height.
    Provides surface area and volume calculations

    Slant heights of the side faces are often different unless the pyramid is perfectly proportional.
    """
    def __init__(
        self,
        lower_rectangle: Rectangle,
        upper_rectangle: Rectangle,
        height: float
    ):
        if not isinstance(lower_rectangle, Rectangle) or not isinstance(upper_rectangle, Rectangle):
            raise TypeError("lower rectangle and upper rectangle must be instances of Rectangle")

        if height <= 0:
            raise ValueError("Height must be positive")
            
        self.lower_rectangle = lower_rectangle
        self.upper_rectangle = upper_rectangle
        self.height = height

    @property
    def slant_height_width(self) -> float:
        return math.sqrt(self.height**2 + ((self.lower_rectangle.width - self.upper_rectangle.width) / 2)**2)

    @property
    def slant_height_length(self) -> float:
        return math.sqrt(self.height**2 + ((self.lower_rectangle.length - self.upper_rectangle.length) / 2)**2)

    @property
    def lateral_surface_area(self) -> float:
        """
        The pyramid has two pairs of different trapezoidal faces, 
        and they depend on the slant heights for the length and width sides.
        """
        return (
            ((self.lower_rectangle.length + self.upper_rectangle.length) * self.slant_height_width) +
            ((self.lower_rectangle.width + self.upper_rectangle.width) * self.slant_height_length)
        )

    @property
    def surface_area(self) -> float:
        """
        The sum of the lateral surface area and the areas of the top and bottom faces
        """
        return self.lateral_surface_area + self.lower_rectangle.area + self.upper_rectangle.area

    @property
    def volume(self) -> float:
        """
        The root of the product of the areas of the base areas represents their geometric means
        """
        return (
            ((1 / 3) * self.height) * 
            (self.lower_rectangle.area + self.upper_rectangle.area + (math.sqrt(self.lower_rectangle.area * self.upper_rectangle.area)))
        )

    def __str__(self) -> str:
        return (
            f"Rectangular pyramid frustrum L={self.lower_rectangle.length:.2f}, W={self.lower_rectangle.width:.2f}, l={self.upper_rectangle.length:.2f}, w={self.upper_rectangle.width:.2f}| "
            f"Height={self.height:.2f}, slant height width={self.slant_height_width:.2f}, slant height length={self.slant_height_length:.2f}| "
            f"Lateral surface area={self.lateral_surface_area:.2f}, surface area={self.surface_area:.2f}, volume={self.volume:.2f}"
        )   