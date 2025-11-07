def filter_less(m,n):
    A =[]
    if m[0] > n:
        return []
    for i in range(len(m)):
        if m[i] <=n:
            A.append(m[i])
        # elif m[i] == n:
        #     A.append(m[i])
        else:
        
            break
    return A
print(filter_less([0,2,4,6,6],6))
print(filter_less([1,2,3,4,5],1))
print(filter_less([700],699))
print(filter_less([-700, -700, -4, -72, -1, -8], -100))