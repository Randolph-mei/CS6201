def read_walden():
    count = 0
    with open('walden.txt',"r") as f:
        for i in f:
            count += 1
        return count
        
print(read_walden())