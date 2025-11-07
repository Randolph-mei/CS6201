# print("Please tell me your name")
# name = input()
# print("OK, you are %s" %name)

#euqal to 

name = input("Please tell me your name\n")
print("OK, you are %s" %name)

#input int type
# num = input("Please tell me your bank password\n")
# print("My bank password is ", type(num))
#use type() to find out the type you want to check
#and you will get My bank password is  <class 'str'>

#then we need do like this
num = input("Please tell me your bank password\n")
num = int(num)
print("My bank password is ", type(num))