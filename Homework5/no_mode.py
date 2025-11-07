def no_mode(L):
    A = {}
    best = 0
    most_num = None
    for x in L:
        if x in A:
            A[x] += 1
        else:
            A[x] = 1
        if A[x] > best:
            best = A[x]
            most_num = x
    
    result = []
    for v in L:
        if v != most_num:
            result.append(v)
    return result

print(no_mode([1, 3, 1, 6, 2]))
print(no_mode([4, 5, 0, 0])) 
print(no_mode([1, 1, 2, 2, 2]))