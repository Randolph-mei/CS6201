def sort_4th(a:list):
    n = len(a)
    for i in range(n-1):
        for j in range(1,n-i):
            if a[j-1] > a[j]:
                a[j - 1],a[j] = a[j],a[j-1]
    return a[3]
a = [2,3,5,1,4]
print(sort_4th(a))