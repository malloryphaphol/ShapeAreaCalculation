from __future__ import annotations
from typing import Optional, TypeVar, Generic

# Generic type for shapes
T = TypeVar('T', bound='ProgLang1Shapes')

class Node(Generic[T]):
    def __init__(self, key: T):
        self.key: T = key
        self.left: Optional[Node[T]] = None
        self.right: Optional[Node[T]] = None

class ProgLang1Shapes:
    def __init__(self, new_name: str, new_dimension: list[float]):
        self.name = new_name
        self.dimension = new_dimension
    def get_name(self) -> str:
        return self.name
    def get_dimension(self) -> list[float]:
        return self.dimension
    def get_area(self) -> float:
        raise NotImplementedError("Subclasses must implement get_area()")
    def compare_to(self, other: 'ProgLang1Shapes') -> int:
        """Compare shapes based on their area"""
        if not isinstance(other, ProgLang1Shapes):
            raise TypeError("Can only compare with another ProgLang1Shapes")
        area_diff = self.get_area() - other.get_area()
        if area_diff < 0:
            return -1
        elif area_diff > 0:
            return 1
        else:
            return 0
    def __str__(self):
        return f"{self.get_name()} // Area: {self.get_area():.2f}"

class ProgLang1BST(Generic[T]):
    def __init__(self):
        self.root: Optional[Node[T]] = None
    def enter(self, key: T) -> None:
        new_node = Node(key)
        if self.root is None:
            self.root = new_node
            return
        current = self.root
        parent = None
        while current is not None:
            parent = current
            cmp = key.compare_to(current.key)
            if cmp == 0:
                return  # Duplicate area, skip
            elif cmp < 0:
                current = current.left
            else:
                current = current.right
        if key.compare_to(parent.key) < 0:
            parent.left = new_node
        else:
            parent.right = new_node
    def search(self, key: T) -> bool:
        temp = self.root
        while temp is not None:
            comp = key.compare_to(temp.key)
            if comp == 0:
                return True
            elif comp < 0:
                temp = temp.left
            else:
                temp = temp.right
        return False
    def delete(self, key: T) -> None:
        parent = None
        temp = self.root
        is_left_child = False
        while temp is not None and key.compare_to(temp.key) != 0:
            parent = temp
            if key.compare_to(temp.key) < 0:
                temp = temp.left
                is_left_child = True
            else:
                temp = temp.right
                is_left_child = False
        if temp is None:
            return  # Key not found
        # Case 1: No children
        if temp.left is None and temp.right is None:
            if temp == self.root:
                self.root = None
            elif is_left_child:
                parent.left = None
            else:
                parent.right = None
        # Case 2: One left child
        elif temp.right is None:
            if temp == self.root:
                self.root = temp.left
            elif is_left_child:
                parent.left = temp.left
            else:
                parent.right = temp.left
        # Case 3: One right child
        elif temp.left is None:
            if temp == self.root:
                self.root = temp.right
            elif is_left_child:
                parent.left = temp.right
            else:
                parent.right = temp.right
        # Case 4: Two children
        else:
            successor_parent = temp
            successor = temp.right
            while successor.left is not None:
                successor_parent = successor
                successor = successor.left
            temp.key = successor.key
            if successor_parent == temp:
                successor_parent.right = successor.right
            else:
                successor_parent.left = successor.right
    def height(self) -> int:
        return self._height(self.root)
    def _height(self, tree: Optional[Node[T]]) -> int:
        if tree is None:
            return 0
        return 1 + max(self._height(tree.left), self._height(tree.right))
    def in_order_traversal(self) -> None:
        self._in_order_traversal(self.root)
    def _in_order_traversal(self, node: Optional[Node[T]]) -> None:
        if node is not None:
            self._in_order_traversal(node.left)
            print(node.key)
            self._in_order_traversal(node.right)