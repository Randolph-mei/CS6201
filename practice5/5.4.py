def small_value(A):
    min_key = ''
    A_values = list(A.values())
    min_value = A_values[0]
    for i in A_values:
        if i < min_value:
            min_value = i
    for i in A:
        if A[i] == min_value:
            min_key = i
    print(min(list(A.values())))
    print(A.get('IDA',0))
    return min_key


print(small_value({'JFK':5,'IDK':2,'IDA':4}))