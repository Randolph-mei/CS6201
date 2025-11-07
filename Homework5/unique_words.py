def unique_words(L):
    P = [',','.','!',"'",'"','?']
    A = L
    for ch in P:
        A = A.replace(ch,' ')
    A= A.lower()
    L = A.split()
    result = []
    for c in L:
        if c == "i":
            element = "I"
        else:
            element = c

        if element not in result:
            result.append(element)
    return result

print(unique_words("I know you know.")) 
print(unique_words("A good idea, a lot of good."))
