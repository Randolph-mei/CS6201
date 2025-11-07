#Write a function frequent_char that takes as argument a string and returns whichever character in the string appears most frequently 
#(assume this will be a unique character).
def frequent_char(a):
    A = {}
    for ch in a:
        if ch in A:
            A[ch] += 1
        else:
            A[ch] = 1
    #b = max(A,key=A.get)
    #return b
    most_char = None
    most_count = 0
    for ch in A:#A[ch]是值value
        if A[ch] > most_count:
            most_count = A[ch]
            most_char = ch
    return most_char

print(frequent_char("homework"))