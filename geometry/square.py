class Square:
    """
    Represents a square defined by its sides.

    Provides area and perimeter calculations.
    """
    def __init__(self, side: float):

        if side <= 0:
            raise ValueError("Value must be positive")
            
        self.side = side

    @property
    def area(self) -> float:
        return self.side**2

    @property
    def perimeter(self) -> float:
        return self.side * 4

    def __str__(self) -> str:
        return (
            f"Square | Area={self.area:.2f}, Perimeter={self.perimeter:.2f}"
        )