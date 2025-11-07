class Grid:
    def __init__(self, x:int, y:int) -> None:
        self.width:int = x
        self.height:int = y
        self.size:int = self.width * self.height
        self.shape:tuple[int, int] = (self.width, self.height)
    
    def __repr__(self) -> str:
        grid_str:str = ""
        count:int = 0
        for j in range(self.height):
            for k in range (self.width):
                if count < 10:
                    grid_str += "[ " + str(count) + "]"
                else:
                    grid_str += "[" + str(count) + "]"
                count += 1
            grid_str += "\n"
        return grid_str

    def is_corner(self, n) -> bool:
        x:int = n % self.width
        y:int = n // self.width
        if (x == 0 or x == self.width - 1) and (y == 0 or y == self.height - 1):
            return True
        return False
    
class CalculationGrid(Grid):
    def __init__(self, x: int, y: int) -> None:
        super().__init__(x, y) 
        self.selectedA = None
        self.selectedB = None
        
    
    def __repr__(self) -> str:
        grid_str:str = ""
        count:int = 0
        for j in range(self.height):
            for k in range (self.width):
                if count < 10:
                    grid_str += "[ " + str(count) + "]"
                else:
                    grid_str += "[" + str(count) + "]"
                count += 1
            grid_str += "\n"
        return grid_str

    def is_corner(self, n) -> bool:
        x:int = n % self.width
        y:int = n // self.width
        if (x == 0 or x == self.width - 1) and (y == 0 or y == self.height - 1):
            return True
        return False
    
    def _in_range(self, n: int) -> bool:
        return 0 <= n < self.size
    
    def select_points(self, a: int, b: int) -> None:
        if a == b:
            return None
        if not (self._in_range(a) and self._in_range(b)):
            return None

        self.selectedA = a
        self.selectedB = b
        return None    
    
    def shared_edge(self):
        if (self.selectedB == None) or (self.selectedA == None):
            return None
        a = self.selectedA
        b = self.selectedB
        if (a// self.width) == (b// self.width):
            return True
        elif (a% self.width) == (b%self.width):
            return True
        else:
            return False
        
    def both_corners(self):
        if (self.selectedB == None) or (self.selectedA == None):
            return None
        a = self.selectedA
        b = self.selectedB
        if (a// self.width == 0) and (b// self.width == 0):
            return True
        elif (a == 0) and (b%self.width == (self.width-1)):
            return True
        elif (a% self.width == (self.width-1)) and (b == 0):
            return True
        elif (a% self.width == (self.width-1)) and (b%self.width == (self.width-1)):
            return True
        else:
            return False    
X = CalculationGrid(4,3)
X.select_points(0,3)
print(X.both_corners())
X.select_points(0,4)
print(X.both_corners())
X.select_points(0,11)
print(X.both_corners())
