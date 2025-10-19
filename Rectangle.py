from BST import ProgLang1Shapes
from InvalidArgumentExceptions import ProgLang1InvalidArgumentException

class ProgLang1Rectangle(ProgLang1Shapes):
    def __init__(self, new_name: str, new_dimension: list[float]):
        super().__init__(new_name, new_dimension)
    def get_area(self) -> float:
        if len(self.get_dimension()) != 2:
            raise ProgLang1InvalidArgumentException(
                "Invalid dimension amount in ProgLang1_Rectangle.java"
            )
        width, height = self.get_dimension()
        rect_area = width * height
        if rect_area < 0.0:
            raise ProgLang1InvalidArgumentException(
                "Rectangle area is negative in ProgLang1_Rectangle.java"
            )
        return rect_area
