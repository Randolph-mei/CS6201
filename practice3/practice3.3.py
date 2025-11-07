def even_smaller(a:int,b:int,c:int) -> int:
#    if not (type(a) in (int,float) and type(b) in (int,float) and type(c) in (int,float)):
    if not(type(a) is int and type(b) is int and type(c) is int ):
#    if type(a) is not int or type(b) is not int or type(c) is not int :
        return False
    
    else:
        '''
        if a > b >= c:
            return c
        elif a > c >= b:
            return b
        elif b > a >= c:
            return c
        elif b > c >= a:
            return a
        elif c > a >= b:
            return b
        elif c > b >= a:
            return a
        else:
            return a
        '''
        if a <=b and a <= c:
            return a
        elif b <= a and b <= c:
            return b
        else:
            return c

print(even_smaller(3,6,12))
print(even_smaller("Tuesday",6,12))
