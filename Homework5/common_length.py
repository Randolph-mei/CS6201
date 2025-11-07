def common_length(L):
    A = {}
    best = 0
    for x in L:
        n = len(x)
        if x in A:
            A[n] += 1
        else:
            A[n] = 1

    best_len = None
    best_times = 0

    for n in A:
        
        c = A[n]
        if c > best_times:
            best_times = c
            best_len = n
        else:
            best_len = n
    return best_len

print(common_length(['flower', 'rind']))             
print(common_length(['bread', 'butter', 'treats'])) 
print(common_length(['sun', 'moon', 'rain']))        