def shared_character(m,n):
    for i in m:
        if i in n:
            return True
    return False
print(shared_character("study","okay"))
print(shared_character("study","learn"))