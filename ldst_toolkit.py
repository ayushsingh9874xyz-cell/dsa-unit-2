# Task 1: Dynamic Array
class DynamicArray:
    def __init__(self, capacity=4):
        self.capacity = capacity
        self.size = 0
        self.array = [None] * self.capacity

    def append(self, x):
        if self.size == self.capacity:
            self._resize()
        self.array[self.size] = x
        self.size += 1

    def _resize(self):
        old_cap = self.capacity
        self.capacity *= 2
        new_array = [None] * self.capacity
        for i in range(self.size):
            new_array[i] = self.array[i]
        self.array = new_array
        print(f"  [Resize Event]: Capacity doubled from {old_cap} to {self.capacity}")

    def pop(self):
        if self.size == 0: return "Underflow"
        val = self.array[self.size - 1]
        self.array[self.size - 1] = None
        self.size -= 1
        return val

    def display(self):
        return f"Array: {self.array[:self.size]} | Size: {self.size} | Capacity: {self.capacity}"

# Task 2 & 3: Linked List, Stack, and Queue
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
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def delete_by_value(self, x):
        if not self.head: return
        if self.head.data == x:
            self.head = self.head.next
            return
        curr = self.head
        while curr.next and curr.next.data != x:
            curr = curr.next
        if curr.next:
            curr.next = curr.next.next

    def traverse(self):
        elems = []
        curr = self.head
        while curr:
            elems.append(str(curr.data))
            curr = curr.next
        print(" -> ".join(elems) if elems else "Empty List")

class DoublyLinkedList(SinglyLinkedList):
    def insert_after_node(self, target, x):
        curr = self.head
        while curr and curr.data != target:
            curr = curr.next
        if curr:
            new_node = Node(x)
            new_node.next = curr.next
            new_node.prev = curr
            if curr.next:
                curr.next.prev = new_node
            curr.next = new_node

    def delete_at_position(self, pos):
        if not self.head: return
        curr = self.head
        if pos == 0:
            self.head = self.head.next
            if self.head: self.head.prev = None
            return
        for _ in range(pos):
            if not curr: return
            curr = curr.next
        if curr:
            if curr.next: curr.next.prev = curr.prev
            if curr.prev: curr.prev.next = curr.next

class Stack:
    def __init__(self):
        self.list = SinglyLinkedList()
    
    def push(self, x):
        self.list.insert_at_beginning(x)
    
    def pop(self):
        if not self.list.head: return None
        val = self.list.head.data
        self.list.head = self.list.head.next
        return val

    def peek(self):
        return self.list.head.data if self.list.head else None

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

# Task 4: Parentheses Checker
def is_balanced(expr):
    s = Stack()
    pairs = {')': '(', '}': '{', ']': '['}
    for char in expr:
        if char in "({[":
            s.push(char)
        elif char in ")}]":
            if s.peek() == pairs[char]:
                s.pop()
            else:
                return False
    return s.peek() is None

# --- Required Test Cases Runner ---
if __name__ == "__main__":
    print("--- TASK 1: Dynamic Array ---")
    da = DynamicArray(2)
    for i in range(1, 11): da.append(i)
    print(da.display())
    print("Popping 3 items:", [da.pop() for _ in range(3)])
    print(da.display())

    print("\n--- TASK 2: Linked Lists ---")
    sll = SinglyLinkedList()
    sll.insert_at_beginning(10); sll.insert_at_end(20); sll.traverse()
    sll.delete_by_value(10); sll.traverse()

    print("\n--- TASK 4: Balanced Parentheses ---")
    test_cases = ["([])", "([)]", "(((", ""]
    for tc in test_cases:
        print(f"'{tc}': {is_balanced(tc)}")