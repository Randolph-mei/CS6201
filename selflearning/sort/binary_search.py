def binary_search_recursion(L,target):
    n = len(L)
    if n == 0:
        return False
    
    mid = n//2
    if L[mid] == target:
        return True
    elif target < L[mid]:
        return binary_search_recursion(L[:mid],target)
    
    else:
        return binary_search_recursion(L[mid+1:],target)
        
    #走到这表明遍历完了都没找到
    return False


L = [1,2,3,4,5]
print(binary_search_recursion(L,2))
