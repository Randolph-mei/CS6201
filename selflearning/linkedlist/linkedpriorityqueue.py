from linkedlist.linkedlist import LinkedList, Node
class PriorityNode(Node):
    def __init__(self, value, priority):
        super().__init__(value)
        self.priority = priority

    def get_priority(self):
        return self.priority

    def set_priority(self, new_priority):
        self.priority = new_priority

class LinkedPriorityQueue(LinkedList):
    def __init__(self):
        super().__init__()

    def enqueue(self, value , priority):
        new_node = PriorityNode(value, priority)

        head = self.get_head()
        if head is None:
            self.set_head(new_node)
            return
        if priority > head.get_priority():
            new_node.set_next(head)
            self.set_head(new_node)
            return
        previous = None
        current = head
        while (current is not None) and (current.get_priority() >= priority):
            previous = current
            current = current.get_next()

        previous.set_next(new_node)
        new_node.set_next(current)

    def dequeue(self):
        head = self.get_head()
        if head is None:
            raise IndexError("dequeue from empty priority queue")

        value = head.get_value()
        nxt = head.get_next()
        self.set_head(nxt)
        return value


