scores = {"Alice":90,"Bob":88,"Tom":91}

#iterate keys
for name in scores:
    print(name,scores[name])
    #in this case, name is just a varable to present
    #I can use other stuff to replace that
    #like for d in scores
#iterate key value pairs
for name,score in scores.items():
    #print(name + "->" + scores)
    #this is a wrong output, bc dict is not str,
    #we cannot use "+", instead
    print(name, "->", score)
    print(f"{name} -> {score}")
#iterate values
for score in scores.values():
    print(score)