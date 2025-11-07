def int_digit_sum(a):
    sum = 0
    while (a > 0):
        sum += a%10
        a = int(a/10)

    return sum




print(int_digit_sum(123))

        
