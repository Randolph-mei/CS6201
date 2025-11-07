def insert_sort(A:list[int])->list:
    
    for i in range(1,len(A)):
        j = i-1
        key = A[i]
        while j>=0 and A[j]>key:
            A[j+1] = A[j]
            j -=1
            A[j+1] = key
        print(A)
    return A
A = [24, 33, 11, 58, 46, 8, 16, 69, 4, 62, 7]
print(insert_sort(A))