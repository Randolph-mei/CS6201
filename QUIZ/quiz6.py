# Write a function min_max_flip that takes one argument, a list of integers. 
# Your function should find all instances of the minimum and all instances of the maximum integer in the list, 
# and it should replace all minima with maxima and all maxima with minima.  
# Do this in place (modify the original list) and return nothing.
#
# Make no use of built in min, max, or sorting functions.


# you can run `python -m doctest -vf quiz.py` at the command line to test your code

# when finished, run `tar -cvf completed_quiz.tar quiz.py` to make a tarball to submit


def min_max_flip(x) -> None:
    min_value = x[0]
    max_value = x[0]
    A = []
    for ch in x:
        if min_value > ch:
            min_value = ch
        if max_value < ch:
            max_value = ch
    print(min_value)
    print(max_value)
    for i in range(len(x)):
        if x[i] == min_value:
            x[i] = max_value
        elif x[i] == max_value:
            x[i] = min_value
        A.append(x[i])
    return A

    """
    >>> A = [1, 2, 3]
    >>> min_max_flip(A)
    >>> A
    [3, 2, 1]
    >>> B = [1, 2, 1, 0, 2]
    >>> min_max_flip(B)
    >>> B
    [1, 0, 1, 2, 0]
    >>> C = [1, 1, 1, 0, 0]
    >>> min_max_flip(C)
    >>> C
    [0, 0, 0, 1, 1]
    """


    # your code here
    # min_val = x[0]
    # max_val = x[0]
    

    # i = 0
    # while i < len(x):
    #     if x[i] > max_val:
    #         max_val = x[i]
    #     if x[i] < min_val:
    #         min_val = x[i]
    #     i+=1
    # print(min_val,max_val)
    # for i in range(len(x)):
    #     print("i is",x[i])
    #     if x[i] == min_val:
    #         x[i] = max_val
    #     elif x[i] == max_val:
    #         x[i] = min_val
            
    # return

print(min_max_flip([1, 1, 1, 0, 0]))
print(min_max_flip([2, 1, 1, 0, 0]))


