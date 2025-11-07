def alpha_cat(m,n):
    # if len(m)>len(n):
    #     length = len(n)
    # else:
    #     length = len(m)
    # for i in range(length):
    #     if m[i] > n[i]:
    #         return n+" "+m
    #     elif m[i] < n[i]:
    #         return m+" " +n
    #     else:
    #         continue
    if m<n:
        return m + " " + n
    else:
        return n + " " + m
             
print(alpha_cat('two','three'))
print(alpha_cat('aa','aaaa'))
