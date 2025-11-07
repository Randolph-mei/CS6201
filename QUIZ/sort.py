# Write a function that accepts a list argument and returns True if the list can be sorted, and returns False otherwise
# The list can be sorted if the < operator is supported between all pairs of elements in the list

# Make no use of built in min, max, or sorting functions; do not use try/except blocks
def sortable(L:list) -> bool:
    n = len(L)
    for i in range(n):
        for j in range(i + 1, n):
            stack = [(L[i], L[j])]
            while stack:
                x, y = stack.pop()

                # 数字家族：int/float/bool 彼此可比
                if isinstance(x, (int, float, bool)) and isinstance(y, (int, float, bool)):
                    continue

                # 字符串只能和字符串比较
                if isinstance(x, str) and isinstance(y, str):
                    continue

                # 同为 tuple：按字典序会逐对比较，压栈检查对应元素
                if type(x) is tuple and type(y) is tuple:
                    m = len(x) if len(x) < len(y) else len(y)
                    for k in range(m):
                        stack.append((x[k], y[k]))
                    continue

                # 同为 list：同理
                if type(x) is list and type(y) is list:
                    m = len(x) if len(x) < len(y) else len(y)
                    for k in range(m):
                        stack.append((x[k], y[k]))
                    continue

                # 其他组合（如数字 vs 字符串、数字 vs 元组、字符串 vs 元组等）不可比较
                return False
    return True

print(sortable(['a', 'B', 'c']))
print(sortable([1, 'b', 2]))
print(sortable([1, (2, 3)]))
print(sortable([1, False, 0]))
print(sortable([0.0, 2.0, 1]))

"""
    >>> sortable([1, 3, 2])
    True
    >>> sortable([0.0, 2.0, 1])
    True
    >>> sortable([1, False, 0])
    True
    >>> sortable(['a', 'B', 'c'])
    True
    >>> sortable([1, 'b', 2])
    False
    >>> sortable([1, (2, 3)])
    False
    """