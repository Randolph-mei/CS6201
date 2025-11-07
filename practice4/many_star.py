def many_star(m):
    if len(m) <=2:
        return m
    return m[0]+ '*'*(len(m)-2) + m[-1]
print(many_star("practice"))
print(many_star("my"))