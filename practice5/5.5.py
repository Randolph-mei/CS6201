def longest_shortest(L):
    longest_string = L[0] 
    shortest_string = L[0]

    for strings in L:
        if len(strings) < len(shortest_string):
            shortest_string = strings
        if len(strings) > len(longest_string):
            longest_string = strings
    return (shortest_string,longest_string)
L = ["nihao","apple","banana"]
print(longest_shortest(L))