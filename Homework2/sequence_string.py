def sequence_string(n):
    str_1=''
    if n % 5 == 0:
        return n
    else:
        if n <= 5:
            for i in range(n,5 + 1):
                str_1+= str(i)+' '
            
        else:
            m = (int(n/5) + 1)*5
            for i in range(n,m + 1):
                str_1 += str(i) + ' '
        

        return str_1


print(sequence_string(2))
print(sequence_string(7))
print(sequence_string(15))
