def count_file_lines():
    count_num = 0
    count_char = 0
    with open("walden.txt","r")as f:
        for i in f:
            count_num += 1
            count_char += len(i)
        return count_num,count_char
    
print(count_file_lines())