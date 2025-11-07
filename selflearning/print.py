def max_arr(A):
    M = []
    n = len(A)
    M.append(A[0])
    for i in range(1,n):
        if A[i]>M[i-1]:
            
            M.append(A[i])
        else:
            M.append(M[i-1])            
    return M

A = [4,1,2,3,5]
print(max_arr(A))