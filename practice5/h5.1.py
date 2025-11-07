def no_mode(a):
    d = {}
    mode_key = ''
    max_frequency = 0
    new_list = []
    for ch in a:
        if ch in d:
            d[ch] += 1
        else:
            d[ch] = 1
    #print(d)
    for i in d:
        if d[i] > max_frequency:
            max_frequency = i
            mode_key = i
    #print(max_frequency)
    #print(mode_key)
    for i in d:
        if i != mode_key:
            new_list.append(i)
    return new_list
print(no_mode([1,2,1,6]))


