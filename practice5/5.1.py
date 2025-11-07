def frequency_dict(s):
    A = {}
    for ch in s:
        if ch in A:
            A[ch] += 1
        else:
            A[ch] = 1
    return A

print(frequency_dict("Dictionary"))


