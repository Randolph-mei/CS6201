def swap_next_to_zero(m):
    count = 0
    A = []
    zero_id = []
    for i in range(len(m)):
        if m[i] == 0:
            A.append(m[i+1]) # [x,y]
            zero_id.append(i+1) #[1,3]
    A[1] = A[0] #[x,x]
    m[zero_id[1]] = A[1]
    return m
print(swap_next_to_zero([0,'x',0,'y']))
print(swap_next_to_zero([1,0,2,3,0,4]))

dit = {}
dit[1] = "x" #= {1:x}


