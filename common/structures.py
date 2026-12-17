"""
Small helper classes used by some problems (linked lists, trees).

You do not need to edit this file. The tests build these objects for you,
so your function just receives a ListNode / TreeNode / DoublyNode.
"""

from collections import deque
from typing import List, Optional


class ListNode:
    """One box in a singly linked list: a value and a pointer to the next box."""

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode({self.val})"


class DoublyNode:
    """One box in a doubly linked list: a value, a pointer back and a pointer forward."""

    def __init__(self, val=0, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

    def __repr__(self):
        return f"DoublyNode({self.val})"


class TreeNode:
    """One node of a binary tree: a value, a left child and a right child."""

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.val})"


# ---------- converters (used by the tests) ----------

def list_to_ll(values: List) -> Optional[ListNode]:
    dummy = tail = ListNode()
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def ll_to_list(head: Optional[ListNode]) -> List:
    out = []
    while head is not None:
        out.append(head.val)
        head = head.next
        if len(out) > 100000:
            raise AssertionError("Linked list has a cycle (or is far too long).")
    return out


def list_to_dll(values: List) -> Optional[DoublyNode]:
    head = tail = None
    for v in values:
        node = DoublyNode(v)
        if head is None:
            head = tail = node
        else:
            tail.next = node
            node.prev = tail
            tail = node
    return head


def dll_to_list(head: Optional[DoublyNode]) -> List:
    """Walk forward and also check every 'prev' pointer is correct."""
    out = []
    prev = None
    while head is not None:
        assert head.prev is prev, f"Node {head.val} has a wrong 'prev' pointer."
        out.append(head.val)
        prev = head
        head = head.next
        if len(out) > 100000:
            raise AssertionError("List has a cycle (or is far too long).")
    return out


def list_to_tree(values: List) -> Optional[TreeNode]:
    """Level-order list -> tree. None means 'no node here'."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def tree_to_list(root: Optional[TreeNode]) -> List:
    """Tree -> level-order list (None for missing nodes, trailing Nones removed)."""
    if root is None:
        return []
    out = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
        else:
            out.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out
