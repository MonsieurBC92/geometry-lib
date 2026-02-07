class Rectangle:
    """
    Represents a rectangle defined by its length and width.

    Provides area and perimeter calculations.
    """
    def __init__(
        self,
        length: float,
        width: float
    ):

        if length <= 0 or width <=0:
            raise ValueError("Values must be positive")
            
        self.length = length
        self.width = width

    @property
    def area(self) -> float:
        return self.width * self.length

    @property
    def perimeter(self) -> float:
        return (self.length + self.width) * 2

    def __str__(self) -> str:
        return (
            f"Rectangle | Area={self.area:.2f}, Perimeter={self.perimeter:.2f}"
        )