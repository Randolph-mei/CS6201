import random
num = random.randint(1,10)
count = 1
# while count <= 3:
    
#     guess_num = int(input("Please print the number you guess\n"))
#     if guess_num < num:
#             print("num is greater")           
#     elif guess_num > num:
#             print("num is smaller")         
#     else:
#             print(True)
#             break
#     count += 1 
# else:
#     print("More than 3 times, out!")
flag = True
while flag:
    guess_num = int(input("Please print the number you guess\n"))
    count += 1
    if guess_num == num:
        print("Correct")
        flag = False
    else:
        if guess_num > num:
            print("you guess bigger")
        else:
            print("you guess smaller")
print(f"you guess {count} times")

