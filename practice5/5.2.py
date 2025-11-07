def frequent_char(s):
    A = {}
    count = 0
    fre_char = ""
    for ch in s:
        if ch in A:
            A[ch] += 1
            
        else:
            A[ch] = 1
    for ch in A:
        if A[ch] > count:
            fre_char = ch
            count = A[ch]
    return fre_char
    


print(frequent_char("dictionary"))