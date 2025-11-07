#write a function sum_str_digits that accepts a string argument, find all the numeric digits in the string,
#and returns the sum of numbers
#make no use of the str.isalpha() and str.isnumeric() builtins
#make no use of try/except blocks
# you can run `python -m doctest -vf quiz.py` at the command line to test your code
# when finished, run `tar -cvf completed_quiz.tar quiz.py` to make a tarball to submit
'''
sum_str_digits("123a")
6
sum_str_digits("1x2x")
3
'''

def sum_str_digits(a):
    A = ['1','2','3','4','5','6','7','8','9','0']
    sum = 0
    for i in range(len(a)):
        if a[i] in A:
            sum += int(a[i])
    return sum
print(sum_str_digits("123a"))
print(sum_str_digits("1x2x"))
