a = [5,3,4,7,2]
def buble_sort(a):
    count = 0
    n = len(a)
    for i in range(0,n-1):
        for j in range(0,n-i-1):
            if a[j]>a[j+1]:
                count += 1
                a[j],a[j+1] = a[j+1],a[j]

        print(f"{i+1}turn,exchange {count} times")
        if count == 0:
            break
    return a

print(buble_sort(a))
