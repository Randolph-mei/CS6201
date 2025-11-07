def one_star(n):
    if len(n)<2:
        return n
    
    return n[0] +'*'+n[2: ]
print(one_star("vote"))
print(one_star("study"))