def shorter_string(m,n):
    if len(m) < len(n):
        return m
    elif len(m) > len(n):
        return n
    else:
        return "same"
    
print(shorter_string("study","okay"))
print(shorter_string("poke","type"))