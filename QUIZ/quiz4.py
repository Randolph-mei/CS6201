# write a python function called `int_even_digit_sum`
## the function should take one integer argument
## the integer will be positive
## the function should return the sum of the "even" digits of the integer
## do not convert the int to a string
##
## The "even" digits are the second, fourth, sixth, etc. digits, counted from the right:
## i.e. the 10s, 1_000s, 100_000s places, etc.
##
## 1256
## ^ ^
## int_even_digit_sum(1256) returns 6
##
## 23423
##  ^ ^
## int_even_digit_sum(23423) returns 5
def int_even_digit_sum(a):
    count = 0
    sum = 0
    while (a > 0):
        r = a%10
        a = int(a/10)
        
        if (count%2 != 0):
            sum += r
        count += 1    

    return sum


# you can run `python -m doctest -vf quiz.py` at the command line to test your code

# when finished, run `tar -cvf completed_quiz.tar quiz.py` to make a tarball to submit

# the logic to solve this problem:
## use a loop to visit each "decimal place" using integer division by 10
## use modulus to determine the value of the decimal place
## use a counter to track which digit you're visiting
## there are many ways to implement this!

#def int_even_digit_sum(a):
    """
    >>> int_even_digit_sum(100)
    0
    >>> int_even_digit_sum(123)
    2
    >>> int_even_digit_sum(12)
    1
    >>> int_even_digit_sum(1256)
    6
    """
    # your code here
    # sum_even_digits = 0
    # counter = 0
    # while(a > 0):
    #     r = a%10
    #     a = a//10
    #     if(counter%2 != 0):
    #         sum_even_digits += r
    #     counter +=1
    # return sum_even_digits

print(int_even_digit_sum(12345))

