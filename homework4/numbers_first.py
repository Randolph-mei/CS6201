def number_first(m):
    A = []
    B = []
    for i in m:
        if not(type(i) in (int,float)):#判断类型
            B.append(i)
        else:
            A.append(i)


    return A + B
print(number_first([1,3.0,'soap',0]))
print(number_first(['brooms',4,'towels']))
print(number_first([1,2,3,4,5]))