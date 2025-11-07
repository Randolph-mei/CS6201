def shared_stem(a,b):
    A =[]
    if len(a)>len(b):
        length = len(b)
    else:
        length = len(a)
    for i in range(length):
        if a[i] == b[i]:
            A.append(a[i])
        else:
            break
    return''.join(A)
print(shared_stem('look','lot'))
print(shared_stem('flower', 'flow'))
print(shared_stem('crawler', 'petals'))