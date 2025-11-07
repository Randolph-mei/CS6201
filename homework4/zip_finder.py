def zip_finder(x):
    for i in x:
        if type(i) is int:
            if 10000 <= i < 100000:
                return i
    return 0
print(zip_finder([1,4,'Alan',20052]))
print(zip_finder(['False',20003,-5,"DC"]))