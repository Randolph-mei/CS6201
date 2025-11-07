class Grid:
    def __init__(self, x: int, y: int) -> None:
        self.width = x
        self.height = y
        self.size = x * y

    def __repr__(self) -> str:
        parts = []
        count = 0
        for r in range(self.height):
            row = []
            for c in range(self.width):
                row.append(f"[{count:2d}]")
                count += 1
            parts.append("".join(row))
        return "\n".join(parts)

print(Grid(3, 4))  # 直接 print 对象，得到上面排版好的网格
