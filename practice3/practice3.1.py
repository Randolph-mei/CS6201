'''
def multiple_digits(x):
    if type(x) != int:
        return False
    elif x >= 10:
        return True
    elif x <= -10:
        return True
    else:
        return False

i = multiple_digits(5)
j = multiple_digits('lemon')
k = multiple_digits(-12)
'''
def multiple_digits(x:int) -> int:
    if type(x) != int:
        return False
    elif type(x) == int:
        return type(x)
    else:
        return "wrong"

print(multiple_digits(5))
print(multiple_digits('lemon'))
print(multiple_digits(-12))