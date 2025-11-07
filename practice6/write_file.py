#"r" is read
#"w" is write
#"a" is add
with open ("example.txt", "r") as f:
    print(f.readline())
    #读一行
    print(f.readlines())
    #读剩下所有行 
    f.write("Hello,World!\n")
    #"w"模式会清空原内容