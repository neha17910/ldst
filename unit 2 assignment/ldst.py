# Student Name: Neha
# Roll No.: 2501730466
# Section: G
# Course: Data Structures (ETCCDS202)
# Assignment: Linear Data Structures Toolkit (LDST)

import ctypes

# ---------------------------------------------------------
# TASK 1: Dynamic Array Simulation
# ---------------------------------------------------------
class DynamicArray:
    def __init__(self, capacity=2):
        self.n = 0  # Actual number of elements
        self.capacity = capacity
        self.A = self._make_array(self.capacity)

    def _make_array(self, c):
        return (c * ctypes.py_object)()

    def append(self, x):
        if self.n == self.capacity:
            print(f"--- Resizing: Capacity doubled from {self.capacity} to {self.capacity * 2} ---")
            self._resize(2 * self.capacity)
        self.A[self.n] = x
        self.n += 1

    def _resize(self, c):
        B = self._make_array(c)
        for i in range(self.n):
            B[i] = self.A[i]
        self.A = B
        self.capacity = c

    def pop(self):
        if self.n == 0:
            return "Array is empty"
        val = self.A[self.n-1]
        self.A[self.n-1] = None
        self.n -= 1
        return val

    def __str__(self):
        return "[" + ", ".join(str(self.A[i]) for i in range(self.n)) + "]"

# ---------------------------------------------------------
# TASK 2: Linked List Operations
# ---------------------------------------------------------
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None # Used for Doubly Linked List

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, x):
        new_node = Node(x)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, x):
        new_node = Node(x)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def delete_by_value(self, x):
        curr = self.head
        prev = None
        while curr:
            if curr.data == x:
                if prev: prev.next = curr.next
                else: self.head = curr.next
                return True
            prev = curr
            curr = curr.next
        return False

    def traverse(self):
        elements = []
        curr = self.head
        while curr:
            elements.append(str(curr.data))
            curr = curr.next
        print(" -> ".join(elements) if elements else "List is empty")

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, x):
        new_node = Node(x)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node
        new_node.prev = curr

    def insert_after_node(self, target, x):
        curr = self.head
        while curr:
            if curr.data == target:
                new_node = Node(x)
                new_node.next = curr.next
                new_node.prev = curr
                if curr.next: curr.next.prev = new_node
                curr.next = new_node
                return
            curr = curr.next

    def delete_at_position(self, pos): # 0-indexed
        if not self.head: return
        curr = self.head
        if pos == 0:
            self.head = curr.next
            if self.head: self.head.prev = None
            return
        for i in range(pos):
            if curr.next: curr = curr.next
            else: return
        if curr.next: curr.next.prev = curr.prev
        if curr.prev: curr.prev.next = curr.next

    def traverse(self):
        elements = []
        curr = self.head
        while curr:
            elements.append(str(curr.data))
            curr = curr.next
        print(" <-> ".join(elements) if elements else "List is empty")

# ---------------------------------------------------------
# TASK 3: Stack & Queue (Using Singly Linked List)
# ---------------------------------------------------------
class Stack:
    def __init__(self):
        self.storage = SinglyLinkedList()
        self.size = 0

    def push(self, x):
        self.storage.insert_at_beginning(x)
        self.size += 1

    def pop(self):
        if self.is_empty(): return None
        val = self.storage.head.data
        self.storage.head = self.storage.head.next
        self.size -= 1
        return val

    def peek(self):
        return self.storage.head.data if self.storage.head else None

    def is_empty(self):
        return self.size == 0

class Queue:
    def __init__(self):
        self.head = None
        self.tail = None

    def enqueue(self, x):
        new_node = Node(x)
        if not self.tail:
            self.head = self.tail = new_node
            return
        self.tail.next = new_node
        self.tail = new_node

    def dequeue(self):
        if not self.head: return None
        val = self.head.data
        self.head = self.head.next
        if not self.head: self.tail = None
        return val

    def front(self):
        return self.head.data if self.head else None

# ---------------------------------------------------------
# TASK 4: Application - Balanced Parentheses Checker
# ---------------------------------------------------------
def is_balanced(expr):
    stack = Stack()
    pairs = {')': '(', '}': '{', ']': '['}
    for char in expr:
        if char in "({[":
            stack.push(char)
        elif char in ")}]":
            if stack.is_empty() or stack.pop() != pairs[char]:
                return False
    return stack.is_empty()

# ---------------------------------------------------------
# MAIN RUNNER (Test Cases)
# ---------------------------------------------------------
if __name__ == "__main__":
    print(f"--- LDST Assignment Execution (Neha - {2501730466}) ---")

    # Testing Dynamic Array
    print("\n[Task 1: Dynamic Array]")
    da = DynamicArray(2)
    for i in range(1, 12): da.append(i) # Append 10+ items
    print("Array after appends:", da)
    for _ in range(3): da.pop()
    print("Array after 3 pops:", da)

    # Testing Linked Lists
    print("\n[Task 2: Linked Lists]")
    sll = SinglyLinkedList()
    sll.insert_at_beginning(3)
    sll.insert_at_end(3)
    sll.delete_by_value(3)
    sll.traverse()

    dll = DoublyLinkedList()
    dll.insert_at_end(10)
    dll.insert_at_end(20)
    dll.insert_after_node(10, 15)
    dll.delete_at_position(0)
    dll.traverse()

    # Testing Parentheses Checker
    print("\n[Task 4: Parentheses Checker]")
    test_cases = ["([])", "([)]", "(((", ""]
    for tc in test_cases:
        result = "Balanced" if is_balanced(tc) else "Not balanced"
        print(f"'{tc}' -> {result}")