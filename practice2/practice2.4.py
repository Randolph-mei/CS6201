import math
def one_num(num):
    if num == int(num):
        return num
    elif (math.ceil(num) - float(num)) > (float(num) - math.floor(num)):
        return math.floor(num)

    elif (math.ceil(num) - float(num)) < (float(num) - math.floor(num)):
        return math.ceil(num)
    else:
        return"something is wrong"


print(one_num(2.6))
print(one_num(3.1))