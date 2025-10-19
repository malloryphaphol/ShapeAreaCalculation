from BST import ProgLang1Shapes
from InvalidArgumentExceptions import ProgLang1InvalidArgumentException
import math

class ProgLang1Triangle(ProgLang1Shapes):
    def __init__(self, new_name: str, new_dimension: list[float]):
        super().__init__(new_name, new_dimension)
    def get_area(self) -> float:
        if len(self.get_dimension()) != 3:
            raise ProgLang1InvalidArgumentException(
                "Invalid amount of dimension in file: ProgLang1_Triangle.java"
            )
        a, b, c = self.get_dimension()
        s = (a + b + c) / 2.0
        tri_area = math.sqrt(s * (s - a) * (s - b) * (s - c))
        if tri_area <= 0.0:
            raise ProgLang1InvalidArgumentException(
                "Invalid triangle sides in file: ProgLang1_Triangle.java"
            )
        return tri_area
