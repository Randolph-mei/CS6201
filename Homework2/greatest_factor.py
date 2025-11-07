def greatest_factor(n):
    for i in range(n-1, 0, -1):
        if n % i == 0:
            return i




print(greatest_factor(7))
print(greatest_factor(20))