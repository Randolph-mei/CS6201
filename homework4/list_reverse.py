def list_reverse(m):
    A = []
    for i in range(len(m)):

        A.append(m[-i-1])
    return A
print(list_reverse([2,3,5]))
print(list_reverse(["maple","cherry","ash","oak"]))
print(list_reverse([]))