from linkedlist import LinkedList,Node

class MergeLinkedlist(LinkedList):
    def merge_sorted(self,other):
        h1 = self.get_head()
        h2 = other.get_head()

        if h1 is None:
            self.set_head(h2)
            other.set_head(None)
            return 
        if h2 is None:
            return
        if h1.get_value() <= h2.get_value():
            new_head = h1
            h1 = h1.get_next()
        else:
            new_head = h2
            h2 = h2.get_next()
        
        tail = new_head
        
        while h1 is not None and h2 is not None:
            if h1.get_value() <= h2.get_value():
                tail.set_next(h1)
                tail = h1
                h1 = h1.get_next()
            else:
                tail.set_next(h2)
                tail = h2
                h2 = h2.get_next()
        if h1 is not None:
            tail.set_next(h1)
        else:
            tail.set_next(h2)
        self.set_head(new_head)
        other.set_head(None)
        return 
A = MergeLinkedlist()
B = MergeLinkedlist()
A.append(3)
A.append(5)
A.append(7)

B.append(1)
B.append(4)
B.append(6)

print(A) 
print(B)  
A.merge_sorted(B)
print(A)
    
