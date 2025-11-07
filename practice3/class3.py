def f(x:float) -> float:
    j = 1
    while True:
        if j + 1 > x:
            return j
        j = j + 1

print(f(2**95))
print("otis")