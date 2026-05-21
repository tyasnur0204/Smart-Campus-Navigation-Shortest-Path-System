"""
data_structures/linked_list.py
Implementasi node dasar Linked List.
Digunakan oleh Stack (LIFO) dan Queue (FIFO).
"""
from typing import Optional

class _LLNode:
    """Node tunggal pada Linked List. Big-O: O(1) untuk pembuatan node."""
    def __init__(self, data):
        self.data = data
        self.next: Optional['_LLNode'] = None
