import math
def time_convert_return(input_int):
    days = input_int/(60*60*24)
    truncate = (math.floor(days * 100000 ))/ 100000
    output = str(input_int) + " seconds is " + str(truncate) + " days"
    return output
time_convert_return(500)
time_convert_return(2000)