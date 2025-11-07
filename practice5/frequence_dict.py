#Write a function frequency_dict that takes as argument a string and returns a dictionary of character frequencies.
def frequency_dict(a):
    A = {}#需要定义一个空字典来记录
    for ch in a:
        if ch in A:
            A[ch] += 1
        else:
            A[ch] = 1
    return A
        
print(frequency_dict("homework"))