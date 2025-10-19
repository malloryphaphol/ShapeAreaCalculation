from typing import Generic, TypeVar, Optional

T = TypeVar('T')  # Generic type parameter
class Node(Generic[T]):
    def __init__(self, key: T):
        self.key: T = key
        self.left: Optional['Node[T]'] = None
        self.right: Optional['Node[T]'] = None
