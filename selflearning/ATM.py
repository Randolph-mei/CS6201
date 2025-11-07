#money 记录银行卡余额,默认5000000
#name 记录客户姓名(程序启动时输入)
#定义:1,查询余额函数 2,存款函数 3,取款函数 4,主菜单函数
#要求:
# 1,启动后要求输入客户姓名
# 2,查询余额存款取款后都会返回主菜单
# 3,存款取款后,都应显示一下当前的余额
# 4,客户选择退出或者输入错误,程序会退出,否则一直运行
money = 5000000
name = None
name = input("please print your name: ")
def query(show_header):
    if show_header:
        print("------rest money------")
    print(f"{name}'s rest money is {money}")

def deposit(num):
    print("------save------")
    global money
    num = int(num)
    money += num
    print(f"you saved {num} yuan")
    print(f"{name},hello, your deposit now is {money}.")
    query(False)

def withdraw(num):
    print("------withdraw------")
    global money
    num = int(num)
    money -= num
    print(f"you withdrawed {num} yuan")
    print(f"{name},hello, your rest money is {money}.")
    query(False)

def main_menu():
    print("------main menu------")
    print(f"{name},hello, welcome to ATM")
    print("query\t\t[print 1]")
    print("save\t\t[print 2]")
    print("withdraw\t[print 3]")
    print("log out\t\t[print 4]")
    return input("please print your choice")

while True:
    keyboard_input = main_menu()
    if keyboard_input == "1":
        query(True)
        continue
    elif keyboard_input == "2":
        num = input("how much you want to save?")
        deposit(num)
        continue
    elif keyboard_input == "3":
        num = input("how much you want to withdraw?")
        withdraw(num)
        continue
    else:
        print("log out")
        break

    
main_menu()


