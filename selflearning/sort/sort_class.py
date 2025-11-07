class SearchList:
    def __init__(self,L):
        self.L:list = list(L)
        self.n = len(L)
        self.left = []
        self.right = []

    def bubble_sort(self,L):
        n = len(L)
        for i in range(n):
            for j in range(0,n-i-1):
                if L[j]>L[j+1]:
                    L[j],L[j+1] = L[j+1],L[j]
        return L
    
    def search(self,L,target,n = None):
        if n is None:
            n = len(L)
        if n == 0:
            return False
        mid = n//2
        if L[mid] == target:
            return True
        elif target < L[mid]:
            return self.search(L[:mid],target,mid)
        else:
            return self.search(L[mid+1:],target,n - mid - 1)

    def merge_sort(self,L = None):
        if L is None:
            L = self.L
        if len(L)<= 1:
            return L
        mid = len(L)//2
        left = self.merge_sort(L[:mid])
        right = self.merge_sort(L[mid:])
        return self._merge(left,right)
        
    def _merge(self,left,right):
        i = j =0
        res = []
        while i < len(left) and j<len(right):
            if left[i] <= right[j]:
                res.append(left[i])
                i +=1
            else:
                res.append(right[j])
                j += 1
        res.extend(left[i:])
        res.extend(right[j:])

        return res



A = SearchList([4, 2, 6, 7, 3, 2])

# 用归并排序得到一个新列表（不修改 A.L）
sorted_L = A.merge_sort()
print(sorted_L)                  # [2, 2, 3, 4, 6, 7]

# 在有序列表上二分查找
print(A.search(sorted_L, 6))     # True

# 如果你想“原地更新” A.L：
A.L = A.merge_sort(A.L)

# 或者用冒泡原地排：A.bubble_sort(A.L); print(A.L) 

