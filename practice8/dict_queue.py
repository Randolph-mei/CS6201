class dict_queue:
    def __init__(self):
        self.content:dict={}
        self.maxk = 0
        self.mink = 0
    def push(self,item):

        self.content[self.maxk] = item
        self.maxk += 1
    
    def pop(self):
        if self.maxk == self.mink:
            raise IndexError("pop from empty queue")
        else:       
            return_val = self.content.pop(self.mink)
            self.mink += 1
        return return_val
    
    def __repr__(self):
        items_in_order = []
        i = self.mink
        while i < self.maxk:
            items_in_order.append(self.content[i])
            i += 1
        return f"data = {items_in_order}"
    
A = dict_queue()
A.push(1)
A.push(2)
A.push(3)
print(repr(A))
print(A.pop())
print(repr(A))

