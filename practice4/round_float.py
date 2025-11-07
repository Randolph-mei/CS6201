import math
A = []
def round_float(m):
    for i in range(len(m)):
        if m[i] - int(m[i]) < 0.5:

            A.append(math.floor(m[i]))
        else:

            A.append(math.ceil(m[i]))
    return A
    
print(round_float([1.2,1.7,2.3]))