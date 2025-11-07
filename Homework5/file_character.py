def file_character(file_path):
    with open(file_path,'r') as in_file:
        lines = in_file.read()

    count = {}
    #count is dict
    for ch in lines:
        count[ch] = count.get(ch,0) + 1

    most_freq = second_freq = 0
    most_char = second_char = ""

    for ch,c in count.items():
        if c > most_freq:
            second_freq,second_char = most_freq,most_char
            most_freq,most_char = c,ch
        elif c > second_freq:
            second_freq,second_char = c,ch
    return second_freq,second_char

R = file_character('metamorphosis.txt')
W = file_character('walden.txt')
print(R)
print(W)
