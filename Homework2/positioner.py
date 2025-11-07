def positioner(num):
    if num < 3:
        return str(num) + " 3" + " 13" + " 31"
    elif num >= 3 and num < 13:
        return "3 " + str(num) + " 13" + " 31"
    elif num >= 13 and num < 31:
        return "3 " + "13 " + str(num) + " 31"
    else:
        return "3" + " 13" + " 31 " + str(num)

print(positioner(2))
print(positioner(1))
print(positioner(15))
print(positioner(200))
print(positioner(13))
