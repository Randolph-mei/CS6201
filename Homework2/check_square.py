import math
def check_square(num):
    if math.sqrt(num) == int(math.sqrt(num)):
        return "Perfect square!"
    else:
        return "Not a perfect square."

print(check_square(4))
print(check_square(9))
print(check_square(10))