import sys
from BST import ProgLang1BST
from Circle import ProgLang1Circle
from Rectangle import ProgLang1Rectangle
from Triangle import ProgLang1Triangle
from Shape import ProgLang1Shapes
from InvalidArgumentExceptions import ProgLang1InvalidArgumentException
from FileFormException import ProgLang1FileFormException

def main():
    args = sys.argv[1:]
    tree = ProgLang1BST()
    if len(args) != 0 and args[0] is not None:
        input_file = args[0]
        try:
            with open(input_file, "r") as read:
                for line in read:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        shapes = line.split()
                        new_shape = shapes[0]
                        if not new_shape:
                            raise ProgLang1InvalidArgumentException("Shape name missing.")
                        dimensions = [float(x) for x in shapes[1:]]
                        if len(dimensions) == 1:
                            circle = ProgLang1Circle(new_shape, dimensions)
                            tree.enter(circle)
                        elif len(dimensions) == 2:
                            rectangle = ProgLang1Rectangle(new_shape, dimensions)
                            tree.enter(rectangle)
                        elif len(dimensions) == 3:
                            triangle = ProgLang1Triangle(new_shape, dimensions)
                            tree.enter(triangle)
                        else:
                            raise ProgLang1InvalidArgumentException("Dimension amount is invalid")

                    except ProgLang1InvalidArgumentException as e:
                        print(f"Invalid data format: {e}", file=sys.stderr)
                    except ValueError as e:  # corresponds to NumberFormatException
                        print(f"Invalid number format: {e}", file=sys.stderr)
                    except Exception as e:
                        print(f"Unknown error occurred: {e}", file=sys.stderr)
            tree.in_order_traversal()
        except FileNotFoundError:
            raise ProgLang1FileFormException(f"File not found: {input_file}")
    else:
        raise ProgLang1InvalidArgumentException("File input is null.")
if __name__ == "__main__":
    main()
