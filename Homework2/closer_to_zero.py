def closer_to_zero(num):
    if num > 0:

        return num - 1
    elif num < 0:
        return num + 1
    else:
        return num

print(closer_to_zero(4))
print(closer_to_zero(-2))
print(closer_to_zero(0))