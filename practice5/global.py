'''
x = 10
def test1():
    global x#如果没有global的话，x+1就是局部变量，在函数内部修改就会报错
    x = x + 1
    print(x)
test1()
'''
#第二种方法
y = 20
def test2(y):
    y = y + 1
    return y
y = test2(y)
print(y)