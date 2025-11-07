# Practice Problem 5.3
# Write a function dict_update that takes two arguments: a dictionary and a string.

# All keys in the dictionary will be strings
# All values in the dictionary will be ints
# If the dictionary already contains the string argument, add one to that string’s value
# If the dictionary does not contain the string argument, add the string to the dictionary as a key, with value 1
# Examples:

# d = {'JFK': 4, 'DCA': 2}
# r = dict_update(d, 'JFK')
# print(r)
# {'JFK': 5, 'DCA': 2}
# d = {'JFK': 4, 'DCA': 2}
# r = dict_update(d, 'IAD')
# print(r)
# {'JFK': 4, 'DCA': 2, 'IAD': 1}
def dict_update(d,y):

    if y in d:
        d[y] += 1
    else:
        d[y] = 1
    return d
d = {'JFK': 4, 'DCA': 2}
print(dict_update(d, 'JFK'))
print(dict_update(d, 'IAD'))