def f(x):
    if (x == int(x)) or (x == float(x)):
#    if [type(x) == int or type(x) == float] and x>=0:
        return x**0.5
    else:
        return False
print(f("otis"))