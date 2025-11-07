class Grid:
    def __init__(self, x:int, y:int) -> None:
        self.width = x
        self.height = y
        self.size = x * y
        self.shape = (x,y)

    def print_grid(self) -> None:
        """
        打印如下形状（以 4x3 为例）：
        [ 0][ 1][ 2][ 3]
        [ 4][ 5][ 6][ 7]
        [ 8][ 9][10][11]
        """
        grid_str = ""
        count = 0
        for r in range(self.width):
        
            for c in range(self.height):
                if count < 10:
                    grid_str += "[" + str(count) + "]"
                else:
                    grid_str += "[" + str(count) + "]"
                count += 1
            grid_str += "\n"
        print(grid_str)
A = Grid(4,3)
A.print_grid()
