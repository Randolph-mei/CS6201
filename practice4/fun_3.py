def list_replace(a,b,c):
#在list——a里面，用c来代替a里面的b
    A = []
    for i in range(len(a)):
        if a[i] == b:
            a[i] = c

            
    return a

print(list_replace([1,2,3,2,1],2,5))    