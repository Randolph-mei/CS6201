def before_comma(m):
    A = ''
    for i in range(len(m)):
        if m[i] != ',':
            A += m[i]
        else:
            break
    return A
print(before_comma("okay,sure"))
print(before_comma("Thanks, I think"))
