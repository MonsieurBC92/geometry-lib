from .square import Square

class Cube:
    """
    Represents the 3D geometric cube shape.
    Provides surface area and volume calculations.
    """
    def __init__(self, square: Square):

        if not isinstance(square, Square):
            raise TypeError("square must be an instance of Square")
            
        self.square = square
        
    @property
    def side(self) -> float:
        return self.square.side
    
    @property
    def surface_area(self) -> float:
        return self.square.area * 6

    @property
    def volume(self) -> float:
        return self.square.side **3

    def __str__(self) -> str:
        return (
            f"Cube | Surface area={self.surface_area:.2f}, Volume={self.volume:.2f}"
        )