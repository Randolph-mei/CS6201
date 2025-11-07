def check_type(m):
    if type(m) == str:
        return m + " is a string"
    elif m > 0:
        return str(m) + " is greater than 0"
    elif m < 0:
        return str(m) + " is less than 0"
    else:
        return 0

print(check_type("hello"))
print(check_type(0))
print(check_type(1.2))