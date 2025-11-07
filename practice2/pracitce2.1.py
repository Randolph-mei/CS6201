def two_four(input_number):
    if input_number > 4:
        print(str(input_number) + " is not between 2 and 4")

    elif input_number < 2:
        print(str(input_number) + " is not between 2 and 4")

    else:
        print(str(input_number) + " is between 2 and 4")


two_four(5)
two_four(3.1)
