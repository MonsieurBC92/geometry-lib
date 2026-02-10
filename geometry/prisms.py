from .triangle import Triangle

class TriangularPrism:
    """
    Represents a triangular prism defined by a triangular base
    and a height (depth).

    Provides surface area and volume calculations.
    """
    def __init__(
        self,
        triangle: Triangle,
        height: float
    ):
        if not isinstance(triangle, Triangle):
            raise TypeError("triangle must be an instance of Triangle")

        if height <= 0:
            raise ValueError("height must be positive")

        self.triangle = triangle
        self.height = height

    @property
    def surface_area(self) -> float:
        """
        Surface area computed using:
        SA = (triangle perimeter × height) + 2 × (triangle area)
        """
        return (self.triangle.perimeter * self.height) + (2 * self.triangle.area)

    @property
    def volume(self) -> float:
        return self.triangle.area * self.height

    def __str__(self) -> str:
        return (
            f"Triangular prism (height={self.height:.2f}) | "
            f"Surface area={self.surface_area:.2f}, Volume={self.volume:.2f}"
        )

class RightTriangularPrism(TriangularPrism):
    """
    Represents a regular triangular prism
    
    """
    def __init__(
        self,
        triangle: Triangle,
        height: float
    ):
        super().__init__(triangle, height)

        if not isinstance(triangle, Triangle):
            raise TypeError("triangle must be an instance of Triangle")

        if height <= 0:
            raise ValueError("height must be positive")
            
        self.triangle = triangle
        self.height = height

    @property
    def surface_area(self) -> float:
        """
        Uses the perimeter and length approach to calculate the surface area.
        An alternative approach is to calculate the rectangular sides individually 
        and add to the two triangular bases.
        """
        return (self.triangle.perimeter * self.height) + (self.triangle.area * 2)

    @property
    def volume(self) -> float:
        return self.triangle.area * self.height

    def __str__(self) -> str:
        return (
            f"Right triangular prism of height {self.height:.2f} | "
            f"Surface area={self.surface_area:.2f}, Volume={self.volume:.2f}"
        )
    
class IsoscelesTriangularPrism(TriangularPrism):
    """
    Represents an Isosceles triangular prism
    
    """
    def __init__(
        self,
        triangle: Triangle,
        height: float
    ):
        super().__init__(triangle, height)

        if not triangle.isosceles_check():
            raise ValueError("triangle must be isosceles")
        
        if not isinstance(triangle, Triangle):
            raise TypeError("triangle must be an instance of Triangle")

        if height <= 0:
            raise ValueError("height must be positive")

        self.triangle = triangle
        self.height = height

    @property
    def surface_area(self) -> float:
        """
        Uses the perimeter and length approach to calculate the surface area.
        An alternative approach is to calculate the rectangular sides individually 
        and add the two triangular bases.
        """
        return (self.triangle.perimeter * self.height) + (self.triangle.area * 2)

    @property
    def volume(self) -> float:
        return self.triangle.area * self.height

    def __str__(self) -> str:
        return (
            f"Isosceles trianglular prism of height {self.height:.2f} | "
            f"Surface area={self.surface_area:.2f}, volume={self.volume:.2f}"
        )