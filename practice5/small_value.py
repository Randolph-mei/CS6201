# Write a function small_value that takes as argument a dictionary and returns the key that has the smallest value. 
# All values will be numbers.

# small_value({'JFK': 5, 'DCA': 2}) returns 'DCA'
# small_value({'JFK': 4, 'DCA': 2, 'IAD': 1}) returns 'IAD'
def small_value(x):
    if x == {}:
        return "Empty Dictionary"
    keys = list(x.keys())
    print(keys)
    min_i = x[keys[0]]
    for i in range(1,len(keys)):
        if x[keys[i]] < min_i:#x[keys[i]] 用“当前键”去字典里取到它的值。
            min_i = i
    return keys[min_i]

print(small_value({'JFK': 5, 'DCA': 2}))
