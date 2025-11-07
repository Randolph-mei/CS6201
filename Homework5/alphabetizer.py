def alphabetizer(L):
    A = []
    for ch in L:
        A.append(ch)
    #A.sort(key=str.lower)
    #return A
    i = 1
    while i < len(A):
        item = A[i]
        j = i -1
        while j >= 0 and A[j].lower() > item.lower():
            A[j + 1] = A[j]
            j -= 1
        A[j + 1] = item
        i += 1
    return A
    
print(alphabetizer(['Bnana','apple']))
