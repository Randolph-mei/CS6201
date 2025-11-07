class PriorityQueue:
    def __init__(self) -> None:
        # 用一个“有序列表”存储所有条目
        # 每个条目是 (val, pri) 二元组：val=值，pri=优先级（数字越小，优先级越高）
        self.contents:list = []

    def insert(self, val, pri) -> None:
        #打包成二元组,方便一起搬运和比较
        x = (val, pri)
        #向优先队列插入一个元素 (val, pri)。
        #目标:插完后,self.contents 仍按 pri 升序（小的在前）。
        # find the correct insertion position
        insert_position = len(self.contents)
        for i in range(len(self.contents)):
            if self.contents[i][1] > x[1]:
                insert_position = i
                break
        # insert in the correct position
        self.contents = self.contents + [None]
        #不能直接在中间空出位置，只能先把列表“扩容”一个空位，再从后往前搬动
        #3.1 扩容：在末尾追加一个“占位符”（None），使长度 +1
        for i in range(len(self.contents)-1, insert_position ,-1):
            self.contents[i] = self.contents[i - 1]
        # j = len(self.contents)- 1
        # while j > insert_position:
        #     self.contents[j] = self.contents[j-1]
        #     j -=1
        self.contents[insert_position] = x

    def extract(self):
        #取出队头元组(val,pri)
        to_return = self.contents[0]
        #删除队头,用切片跳过第一个元素
        self.contents = self.contents[1:]
        #按照题意只返回val,丢弃pri
        return to_return[0]
    
    def __repr__(self):
        return f"PriorityQueue({self.contents})"
    
A = PriorityQueue()
A.insert('love',1)
A.insert('pip',4)
A.insert('suger',3)
print(repr(A))