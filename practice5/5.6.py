def bubble_sort(L):
    i = 0
    count = 0
    while count < len(L):
        if i != len(L) - 1:
            if L[i] < L[i+1]:
                L[i],L[i+1] = L[i+1], L[i]
        i+=1
        print(L)
        if i == len(L):
            i = 0
            count+=1
A = [1,2,3,4,5]
bubble_sort(A)
print(A)


