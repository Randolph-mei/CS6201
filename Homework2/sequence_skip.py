def sequence_skip(m,n):
    str_output = ""
    for i in range(m):
        if(i != n):
            str_output += str(i)
        if(i!= n and i != (m- 1)):
            str_output += " "
    return str_output




print(sequence_skip(5,2))
print(sequence_skip(4,3))
#sequence_skip(6,1)
#sequence_skip(4,5)