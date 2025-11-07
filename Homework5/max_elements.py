def max_elements(T):
    result = []
    for n in range(0,len(T[0])):
        
        max_ele = T[0][n]
        for i in range(1,len(T)):
            if T[i][n] > max_ele:
                max_ele = T[i][n]
            
        result.append(max_ele)
    return tuple(result)

        
print(max_elements([(1.0,2.0), (2.0,3.1), (5.1,7.3), (3.1,9.9), (0.1,2.4)]))
print(max_elements([(1,3,5), (4,3,2)]))