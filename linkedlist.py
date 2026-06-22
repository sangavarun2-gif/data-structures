class Node:
    def __init__(self):
        self.data = None
        self.next = None
class LinkedList :
    def __init__(self):
        self.head = None
    def add_end(self, data):
        new = Node(data)
        if self.head is None:
            self.head = new
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new
     
