def can_sort(A:list) -> list:
    count = 0
    while count < len(A)-1:
        for i in range(len(A)-1):
        
            if A[i] > A[i+1]:
                A[i],A[i+1] = A[i+1],A[i]
        count += 1
        print(A)
            
    return A

print(can_sort([6,3,4,5,2,1]))
print(can_sort(['a','B','c']))
print(can_sort([1,False,0]))
print(type([1,(2,3)]))