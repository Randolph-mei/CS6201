def find_2_smallest(A):
    smallest1 = A[0]
    
    for i in A:
        if i < smallest1:
            smallest2 = smallest1
            i = smallest1
            
        if i<smallest2 and i != smallest1:
            i = smallest2 
    
           
    return smallest2

print(find_2_smallest([4,2,5,3,9]))