# write a python function called `sum_check`
## the function should take three integer arguments
## the function should return bool True if any two of the integers sum to the third
## otherwise, the function should return False

# you can run `python -m doctest -vf quiz.py` at the command line to test your code

# when finished, run `tar -cvf completed_quiz.tar quiz.py` to make a tarball to submit

def sum_check(a, b, c):
    """
    >>> sum_check(1, 1, 2)
    True
    >>> sum_check(2, 3, 1)
    True
    >>> sum_check(0, 1, 0)
    False
    >>> sum_check(-1, 1, 0)
    True
    >>> sum_check(60, 100, 40)
    True
    """
    # your code here
    if (a+b == c):
        return True
    elif(a+c == b):
        return True
    elif(b+c == a):
        return True
    else:
        return False
    
print(sum_check(1, 1, 2))
    
print(sum_check(2, 3, 1))

print(sum_check(0, 1, 0))

print(sum_check(-1, 1, 0))

print(sum_check(60, 100, 40))
