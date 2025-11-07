def two_four(input_number):
    if input_number >2 and input_number <4:

        return str(input_number) + " is between 2 and 4"

    else:
        return str(input_number) + " is not between 2 and 4"

print(two_four(5))
print(two_four(2.2))