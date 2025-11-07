
#定义一个函数，实现功能：1348:sum=3+1  12345：sum = 

def sum_digit(x):
    count = 0
    sum=0
    while x>0:
        y = x%10
        x=x//10
        count += 1
        if (count%2 == 0):#count%2 != 1
            sum+=y
    return sum



print(sum_digit(863412))