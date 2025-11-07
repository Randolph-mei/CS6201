'''
def smaller(a:int,b:int) -> int:

    if type(a)!= int:
        return False
    elif type(b)!= int:
        return False

    else:
        if [type(a) == int] and [type(b) == int]:
                if a < b:
                    return a
                elif b < a:
                    return b
                else:
                    return a
'''
def smaller(a,b):
        if type(a)!= int:
            return False
        elif type(b)!= int:
            return False
        else:
            if a < b:
                return a
            elif b < a:
                return b
            else:
                return a
            

print(smaller(4,6))

print(smaller(4.0,6))
      
print(smaller("5",3))