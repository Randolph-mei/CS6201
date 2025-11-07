# Write a function that takes a list argument; the list will contain only ints.
# Find the int that appears the most in the list
# Subtract that int from every element of the list (in place)
# Return nothing
def subtract_mode(L: list) -> None:
    
    """
    >>> A = [1, 2, 3, 4, 1]
    >>> subtract_mode(A)
    >>> A
    [0, 1, 2, 3, 0]
    >>> B = [2, 2, 1, 2]
    >>> subtract_mode(B)
    >>> B
    [0, 0, -1, 0]
    """
    # mode = L[0]
    # best_count = 0
    # for i in range(len(L)):
    #     x = L[i]
    #     count = 0
    #     for j in range(len(L)):
    #         if L[j] == x:
    #             count += 1
    #     if count >best_count:
    #         best_count = count
    #         mode = x
    # for i in range(len(L)):
    #     L[i] -= mode
    # return None
    counts = {}
    for i in range(len(L)):
        x = L[i]
        if x in counts:
            counts[x] += 1
        else:
            counts[x] = 1
    mode = None
    best = -1
    for k in counts:
        c = counts[k]
        if c > best:
            best = c
            mode = k
    for i in range(len(L)):
        L[i] -= mode
    return None

        
subtract_mode([1, 3, 1, 6, 2, 1])

