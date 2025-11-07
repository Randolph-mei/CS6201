import math
def round_only_float(m):
    A = []
    for i in range(len(m)):
        if m[i] ==     
            if m[i] - int(m[i]) < 0.5:

                A.append(math.floor(m[i]))
            else:

                A.append(math.ceil(m[i]))
    return A