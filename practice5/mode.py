def mode(L):
    d = {}
    for ch in L:
        if(ch in d):
            d[ch] += 1
        else:
            d[ch] = 1
    print(d)

    mostCommon = -1
    mostCommonValue = -1

    for i in d:
        if(d[i] > mostCommonValue):
            mostCommonValue = d[i]
            mostCommon = i
    print(mostCommon, mostCommonValue)

    print(L)
    for i in range (len(L)):
        L[i] = L[i]-mostCommonValue
    print(L)

mode([1,2,2,3,3,3])
