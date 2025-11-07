def i_before_j(i,j) :
    if i < j:
        return str(i) +" before " +str(j)
    elif j < i:
        return str(j) +" before " +str(i)
    else:
        return "Same in alphabet"


print(i_before_j('dog','cat'))
print(i_before_j('coffee','supper'))
print(i_before_j('practice','success'))
print(i_before_j('dog','dog'))
