from InvalidArgumentExceptions import ProgLang1InvalidArgumentException

class ProgLang1Shapes:
    next_id = 1
    def __init__(self, new_name: str, new_dimension: list[float]):
        if new_name is None:
            raise ProgLang1InvalidArgumentException(
                "Shape name is null in file: ProgLang1_Shapes.java"
            )
        if new_name.strip() == "":
            raise ProgLang1InvalidArgumentException(
                "Shape name is empty in file: ProgLang1_Shapes.java"
            )
        if new_dimension is None:
            raise ProgLang1InvalidArgumentException(
                "Dimension is null in file: ProgLang1_Shapes.java"
            )
        for one_dimension in new_dimension:
            if one_dimension < 0.0:
                raise ProgLang1InvalidArgumentException(
                    "Negative dimension in file: ProgLang1_Shapes.java"
                )
        self.name = new_name
        self.dimension = new_dimension
        self.id = ProgLang1Shapes.next_id
        ProgLang1Shapes.next_id += 1
    def get_name(self):
        return self.name
    def get_dimension(self):
        return self.dimension
    def get_id(self):
        return self.id
    def get_area(self) -> float:
        raise NotImplementedError("Subclass must implement get_area()")
    def __lt__(self, other):
        """Less-than comparison based on area (for sorting, etc.)."""
        return self.get_area() < other.get_area()
    def __eq__(self, other):
        """Equality comparison based on area."""
        return self.get_area() == other.get_area()
    def __str__(self):
        try:
            return f"{self.get_id()}: {self.get_name()} // Area: {self.get_area():.2f}"
        except ProgLang1InvalidArgumentException:
            return "Invalid name or area input"