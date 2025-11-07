def merge_sort(L):
    if len(L) <=1:
        return L
    
    mid = len(L)//2
    left = merge_sort(L[:mid])
    right = merge_sort(L[mid:])
    #print(L)
    return merge(left,right)

def merge(a,b):
    i = j =0
    res = []
    while i < len(a) and j<len(b):
        if a[i] <= b[j]:
            res.append(a[i])
            i +=1
        else:
            res.append(b[j])
            j += 1
    res.extend(a[i:])
    res.extend(b[j:])

    return res

L = [24, 33, 11, 58, 46, 8, 16, 69, 4, 62, 7]
print(merge_sort(L))