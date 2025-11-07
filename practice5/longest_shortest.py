# Write a function longest_shortest that takes as argument a list of strings and return a tuple:

# The first item is the length of the shortest string.
# The second item is the length of the longest string.
def longest_shortest(lst):
    max_len = len(lst[0])
    min_len = len(lst[0])

    for i in range(1,len(lst)):
        
        if len(lst[max_len]) < len(lst[i]):
            max_len = i
        if len(lst[min_len]) > len(lst[i]):
            min_len = i
    return (len(min_len),len(max_len))

print(longest_shortest(["study","day"]))