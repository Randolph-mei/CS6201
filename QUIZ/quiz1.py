# write a python function called `repeat_four`
## the function should take an integer argument
## the function should print the argument four times in succession with no spaces
## the function should return the argument multiplied by four

# you can run `python -m doctest quiz.py` at the command line to test your code

# when finished, run `tar -cvf completed_quiz.tar quiz.py` to make a tarball to submit

def repeat_four(int_arg):
    """
    >>> repeat_four(4)
    4444
    16
    >>> print(repeat_four(5) * 2)
    5555
    40
    """
    # your code here
    

    print(str(int_arg)*4)
    return int_arg*4

print(repeat_four(4))

print(repeat_four(5)*2)




