from typing import Optional

# Node untuk Linked List Adjacency List di Graph
class EdgeNode:
    def __init__(self, dest: str, bobot: int):
        self.dest = dest
        self.bobot = bobot
        self.next: Optional['EdgeNode'] = None

# Node Linked List Internal untuk Stack & Queue
class _LLNode:
    def __init__(self, data):
        self.data = data
        self.next: Optional['_LLNode'] = None

# Queue berbasis Linked List (FIFO)
class Queue:
    def __init__(self):
        self._head: Optional[_LLNode] = None
        self._tail: Optional[_LLNode] = None

    def enqueue(self, data) -> None:
        node = _LLNode(data)
        if self._tail:
            self._tail.next = node
        self._tail = node
        if self._head is None:
            self._head = node

    def dequeue(self):
        if self._head is None:
            raise IndexError("dequeue dari Queue kosong")
        data = self._head.data
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        return data

    def is_empty(self) -> bool:
        return self._head is None

# Stack berbasis Linked List (LIFO)
class Stack:
    def __init__(self):
        self._top: Optional[_LLNode] = None

    def push(self, data) -> None:
        node = _LLNode(data)
        node.next = self._top
        self._top = node

    def pop(self):
        if self._top is None:
            raise IndexError("pop dari Stack kosong")
        data = self._top.data
        self._top = self._top.next
        return data

    def is_empty(self) -> bool:
        return self._top is None
