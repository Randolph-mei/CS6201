class string_stack:
    def __init__(self) -> None:
        self.content:str = ""
    def push(self,item:str) ->None:
        self.content = self.content + item
    def pop(self)-> str:
        if len(self.content)>0:
            ch = self.content[-1]
            self.content = self.content[:-1]
        return ch
    
    def __repr__(self)-> str:
        return f"{self.content}"
        
X = string_stack()
X.push("l")
X.push("o")
X.push("v")
X.push("e")
print(repr(X))
print(X.pop())
print(repr(X))