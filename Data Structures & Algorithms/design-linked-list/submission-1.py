class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

class MyLinkedList:
    def __init__(self):
        self.head = Node(0)
        self.tail = Node(0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def get(self, index):
        if index < 0 or index >= self.size:
            return -1
        cur = self.head.next
        for _ in range(index):
            cur = cur.next
        return cur.val

    def addAtHead(self, val):
        new = Node(val)
        nxt = self.head.next
        new.prev = self.head
        new.next = nxt
        self.head.next = new
        nxt.prev = new
        self.size += 1

    def addAtTail(self, val):
        new = Node(val)
        pre = self.tail.prev
        new.prev = pre
        new.next = self.tail
        pre.next = new
        self.tail.prev = new
        self.size += 1

    def addAtIndex(self, index, val):
        if index > self.size:
            return
        if index < 0:
            index = 0
        pre = self.head
        for _ in range(index):
            pre = pre.next
        nxt = pre.next
        new = Node(val)
        new.prev = pre
        new.next = nxt
        pre.next = new
        nxt.prev = new
        self.size += 1

    def deleteAtIndex(self, index):
        if index < 0 or index >= self.size:
            return
        pre = self.head
        for _ in range(index):
            pre = pre.next
        nxt = pre.next.next
        pre.next = nxt
        nxt.prev = pre
        self.size -= 1