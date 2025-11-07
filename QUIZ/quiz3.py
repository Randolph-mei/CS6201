# write a python function called `int_digit_sum`
## the function should take one integer argument
## the integer will be positive
## the function should return the sum of the digits of the integer
## do not convert the int to a string

# you can run `python -m doctest -vf quiz.py` at the command line to test your code

# when finished, run `tar -cvf completed_quiz.tar quiz.py` to make a tarball to submit

def int_digit_sum(a):
    """
    >>> import ast
    >>> with open('quiz.py', 'r') as f: 'str' in [i.func.id for i in ast.walk(ast.parse(f.read())) if type(i) == ast.Call]
    False
    >>> int_digit_sum(100)
    1
    >>> int_digit_sum(123)
    6
    >>> int_digit_sum(12)
    3
    >>> int_digit_sum(10101)
    3
    """
    sum_digits = 0
    counter = 0
    while(a>0):#123
        r = a%10#123%10 = 3
        a = int(a/10)#a = a//10# 12
        sum_digits += r
    return sum_digits

print(int_digit_sum(1234))
print(int_digit_sum(100))

