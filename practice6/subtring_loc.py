def substring_loc(in_str:str,substr:str) -> int:
    A = ""
    for i in range(0,len(in_str)-1):
        if in_str[i]+in_str[i+1] == substr:
            return i
        #可以用slide,比如CD就找两个两个的,比如ACDBC里面找DB,就先找AC,CD,DB
        #in_str[i:i+1]
    for i in range(len(in_str)):
        if in_str[i] == substr:
            return i
        if in_str[-i]+in_str[-i-1] == substr:
            return -i

        
print(substring_loc('ACDBC','CD'))
print(substring_loc('ACDBC','CB'))
print(substring_loc('ACDBC','BD'))
print(substring_loc('BAAAA','AA'))
