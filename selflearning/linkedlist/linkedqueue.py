from linkedlist.linkedlist import LinkedList, Node

class LinkedQueue(LinkedList):
    def __init__(self) -> None:
        super().__init__()
        self.tail = None

    def get_tail(self):
        return self.tail
    def set_tail(self, new_tail):
        self.tail = new_tail


    def enqueue(self, value)-> None:
        new_node = Node(value)
        if self.get_head() is None:
            self.set_head(new_node)
            self.set_tail(new_node)
            return

        tail = self.get_tail()
        tail.set_next(new_node)
        self.set_tail(new_node)

    def dequeue(self):
        head = self.get_head()
        if head is None:
            raise IndexError('Queue is empty')
        value = head.get_value()
        nxt = head.get_next()
        self.set_head(nxt)
        if head.get_next() is None:
            self.set_tail(None)
        return value

q = LinkedQueue()
q.enqueue("a")
q.enqueue("b")
q.enqueue("c")
print(q.dequeue())  # a
print(q.dequeue())  # b
q.enqueue("d")
print(q.dequeue())  # c
print(q.dequeue())  # d