def remove_vowels(a):
    A = ""
    for i in range(len(a)):
        if a[i] not in 'aeiouAEIOU':
            A += a[i]
    return A


print(remove_vowels('made'))
print(remove_vowels('valid'))
print(remove_vowels('HANDLE'))
print(remove_vowels('hymn'))