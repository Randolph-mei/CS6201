class Node:
    def __init__(self, value: any):
        self.value = value
        self.next = None

class Linkedlist:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return
        self.tail.next = new_node
        self.tail = new_node

    def __getitem__(self,index):
        if index < 0 :
            raise IndentationError("Index cannot less than 0")
        current = self.head
        i = 0
        while i<index or current is not None:
            if current is None or current.next is None:
                
            # if current.next is not None:
            #     current = current.next
            #     i += 1
            # else:
            #     raise ValueError("ValueError")

        
        return current
        
A = Linkedlist()
#b = A[2]
A.append("a")
A.append("b")
A.append("c")
print(A[1])