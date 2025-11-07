def common_length(L):
    d = {}
    # for i in L:
    #     d[i] = len(i)
    
    # print(d)

    # freq_dict = {}

    # for i in d.values():
    #     freq_dict[i] = 0
    # for i in d.values():
    #     freq_dict[i] += 1

    for i in range(50):
        d[i] = 0
    
    for i in L:
        d[len(i)] += 1
    
    max_key = max(d, key=d.get)
    
    return max_key #most_freq
  
L = ['bread','butter','treats',"iiiii"]
M = ['flower','rind']
print(common_length(L))
print(common_length(M))

        
