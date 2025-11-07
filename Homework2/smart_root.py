import math
def smart_root(num):

    if num < 0:
        return "The number is negative"
    else:
        return math.floor(math.sqrt(num))

print(smart_root(4))
print(smart_root(2))
print(smart_root(1))
print(smart_root(-1))