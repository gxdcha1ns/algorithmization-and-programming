
from collections import deque



class Stack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if not self.items:
            return None
        return self.items.pop()


class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, value):
        self.items.append(value)

    def dequeue(self):
        if not self.items:
            return None
        return self.items.popleft()


stack = Stack()
stack.push(10)
stack.push(20)
stack.push(30)

print("Stack:")
print("Pop:", stack.pop())
print("Pop:", stack.pop())


queue = Queue()
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)

print("\nQueue:")
print("Dequeue:", queue.dequeue())
print("Dequeue:", queue.dequeue())



class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next

        current.next = new_node

    def pop(self):
        if self.head is None:
            return None

        if self.head.next is None:
            value = self.head.data
            self.head = None
            return value

        current = self.head
        while current.next.next is not None:
            current = current.next

        value = current.next.data
        current.next = None
        return value

    def __str__(self):
        values = []
        current = self.head

        while current is not None:
            values.append(str(current.data))
            current = current.next

        return " -> ".join(values + ["None"])


linked_list = LinkedList()
linked_list.append(10)
linked_list.append(20)
linked_list.append(30)

print("\nLinked List:")
print(linked_list)

linked_list.pop()
print("After pop:", linked_list)
