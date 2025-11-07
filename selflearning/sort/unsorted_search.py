def unsort_search(arr,num):
    for ch in arr:
        if ch == num:
            return ch
        
A = [24, 33, 11, 58, 46, 8, 16, 69, 4, 62, 7]
print(unsort_search(A,8))