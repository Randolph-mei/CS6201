def flip_smallest(a):

    smallest = a[0]
    smallest_index = 0
    for i in range(len(a)):
        if len(a[i]) < len(smallest):
            smallest = a[i]
            smallest_index = i

    reverse = ""
    for ch in smallest:
        reverse = ch + reverse
    a[smallest_index] = reverse
    return a

print(flip_smallest(["easy","to","study"]))

