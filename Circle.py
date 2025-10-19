from BST import ProgLang1Shapes
from InvalidArgumentExceptions import ProgLang1InvalidArgumentException
import math

class ProgLang1Circle(ProgLang1Shapes):
    def __init__(self, new_name: str, new_dimension: list[float]):
        super().__init__(new_name, new_dimension)
    def get_area(self) -> float:
        if len(self.get_dimension()) != 1:
            raise ProgLang1InvalidArgumentException(
                "Invalid amount of dimension in file: ProgLang1_Circle.java"
            )
        radius = self.get_dimension()[0]
        circle_area = math.pi * radius * radius
        if circle_area < 0.0:
            raise ProgLang1InvalidArgumentException(
                "Circle area is negative in file: ProgLang1_Circle.java"
            )
        return circle_area