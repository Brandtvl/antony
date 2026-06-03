# стек
class Stack:
    def __init__(self):
        self.data = []

    def push(self, x):
        self.data.append(x)

    def pop(self):
        if len(self.data) == 0:
            print("стек пустой")
            return
        return self.data.pop()

    def top(self):
        return self.data[-1]

    def print_stack(self):
        print(self.data)


s = Stack()
s.push(1)
s.push(2)
s.push(3)
s.print_stack()   # [1, 2, 3]
print(s.pop())    # 3
print(s.top())    # 2


# очередь
class Queue:
    def __init__(self):
        self.data = []

    def add(self, x):
        self.data.append(x)

    def remove(self):
        if len(self.data) == 0:
            print("очередь пустая")
            return
        return self.data.pop(0)

    def print_queue(self):
        print(self.data)


q = Queue()
q.add(1)
q.add(2)
q.add(3)
q.print_queue()   # [1, 2, 3]
print(q.remove()) # 1


# дек (двусторонняя очередь)
class Deque:
    def __init__(self):
        self.data = []

    def add_left(self, x):
        self.data.insert(0, x)

    def add_right(self, x):
        self.data.append(x)

    def remove_left(self):
        if len(self.data) == 0:
            print("дек пустой")
            return
        return self.data.pop(0)

    def remove_right(self):
        if len(self.data) == 0:
            print("дек пустой")
            return
        return self.data.pop()

    def print_deque(self):
        print(self.data)


d = Deque()
d.add_right(1)
d.add_right(2)
d.add_left(0)
d.print_deque()        # [0, 1, 2]
print(d.remove_left()) # 0
print(d.remove_right())# 2


# связный список
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def add(self, val):
        new = Node(val)
        if self.head is None:
            self.head = new
            return
        curr = self.head
        while curr.next is not None:
            curr = curr.next
        curr.next = new

    def delete(self, val):
        if self.head is None:
            return
        if self.head.val == val:
            self.head = self.head.next
            return
        curr = self.head
        while curr.next is not None:
            if curr.next.val == val:
                curr.next = curr.next.next
                return
            curr = curr.next

    def print_list(self):
        curr = self.head
        while curr is not None:
            print(curr.val, end=" -> ")
            curr = curr.next
        print("None")


ll = LinkedList()
ll.add(1)
ll.add(2)
ll.add(3)
ll.print_list()   # 1 -> 2 -> 3 -> None
ll.delete(2)
ll.print_list()   # 1 -> 3 -> None
