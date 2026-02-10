import math
from typing import Optional, Tuple

class Triangle:
    """
    Represents a triangle defined by three side lengths.

    Provides classification checks (right-angled, isosceles)
    and area computation.
    """
    def __init__(
        self,
        a: float,
        b: float,
        c: float
    ):
        self.a = a
        self.b = b
        self.c = c

    def right_angle_check(self) -> Optional[Tuple[bool, float, float]]:
        a, b, c = sorted([self.a, self.b, self.c])
        if not math.isclose(c**2, a**2 + b**2, rel_tol=1e-9):  
            return False
        
        angle_1 = math.degrees(math.atan(a / b))
        angle_2 = 90 - angle_1
        
        return True, angle_1, angle_2

    def isosceles_check(self) -> Optional[Tuple[bool, float, float, float, float]]:
        if math.isclose(self.a, self.b):
            equal, base = self.a, self.c
        elif math.isclose(self.a, self.c):
            equal, base = self.a, self.b
        elif math.isclose(self.b, self.c):
            equal, base = self.b, self.a
        else:
            return False

        vertex = math.degrees(math.acos((2 * equal**2 - base**2) / (2 * equal**2)))
        side = (180 - vertex) / 2

        height = equal * math.sin(math.radians(side))

        return True, vertex, side, height, base

    @property
    def area(self) -> float:
        a, b, c = sorted([self.a, self.b, self.c])
        right = self.right_angle_check()
        if right is not None:
            return 0.5 * self.a * self.b

        iso = self.isosceles_check()
        if iso is not None:
            _, _, _, height, base = iso
            return 0.5 * base * height

        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))
    
    @property
    def perimeter(self) -> float:
        return self.a + self.b + self.c

    def __str__(self) -> str:
        right = self.right_angle_check()
        area = self.area
        if right:
            _, angle_1, angle_2 = right
            return(
                f"Right-angled triangle: angles are "
                f"90°, {angle_1:.3f}°, {angle_2:.3f}°"
                f"Area is {area:.3f}"
            )
        iso = self.isosceles_check()
        if iso:
            _, vertex, side, _, _ = iso
            return (
                f"Isosceles triangle: vertex angle "
                f"{vertex:.3f}°, side angles {side:.3f}°"
            )

        return "Scalene triangle"