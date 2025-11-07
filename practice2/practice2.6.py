
def sum_skip(m,n):
    total = 0

    for i in range(m+1):

        if i == n:
            continue
        total += i
    return total
'''

def sum_skip(n, k):
    total = 0
    for i in range(n + 1):  # 从 0 到 n
        if i == k:          # 如果遇到要跳过的数
            continue        # 跳过，不加
        total += i
    return total
'''
print(sum_skip(5,4))