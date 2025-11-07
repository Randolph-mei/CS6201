def select_sort(a):
    n = len(a)
    for i in range(n-1):
        min_index = i
        for j in range(i+1,n):
            if a[j]<a[min_index]:
                min_index = j
        if min_index != i:
            print(a)
            a[min_index],a[i] = a[i],a[min_index] 

    return a

a = [5,3,4,7,2]
print(select_sort(a))