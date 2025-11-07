def dict_update(A,b):
    
    for ch in A:
        if b == ch:
            A[ch] += 1
        if b != ch:
            A[b] = 1
        return A
A = {'JKF':4,'DCA':2}
#r = dict_update(A,'JKF')
m = dict_update(A,'ADK')
#print(r)
print(m)
