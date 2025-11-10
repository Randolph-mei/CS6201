class Node:
    def __init__(self, value) -> None:
        self.value = value
        self.next = None

    def get_value(self):
        return self.value
    
    def set_value(self,new_value):
        self.value = new_value
    
    def get_next(self):
        return self.next
    
    def set_next(self,new_next):
        self.next = new_next

class LinkedList:
    def __init__(self) -> None:
        self.head = None

    def get_head(self):
        return self.head
    
    def set_head(self,new_head):
        self.head = new_head

    def append(self, value) -> None:
        new_node = Node(value)
        if self.get_head() is None or value<self.get_head().get_value():
            new_node.set_next(self.get_head())
            self.set_head(new_node)
            return
        prev = None
        cur = self.get_head()
        while cur is not None and cur.get_value() <= value:
            prev = cur
            cur = cur.get_next()

        prev.set_next(new_node)
        new_node.set_next(cur)

    def __repr__(self):
        if self.get_head() is None:
            return "LinkedList is empty"
        s = "LinkedList: "
        cur = self.get_head()
        first = True
        while cur is not None:
            if not first:
                s += "->"
            s += str(cur.get_value())
            cur = cur.get_next()
            first = False
        return s