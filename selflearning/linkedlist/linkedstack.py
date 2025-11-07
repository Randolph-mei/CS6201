from linkedlist.linkedlist import LinkedList, Node

class LinkedStack(LinkedList):
    def push(self,value):
        new_node = Node(value)
        new_node.set_next(self.get_head())
        self.set_head(new_node)

    def pop(self):
        head = self.get_head()
        if head is None:
            raise IndexError('Stack is empty')
        value = head.get_value()
        self.set_head(head.get_next())
        return value
