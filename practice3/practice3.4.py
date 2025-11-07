def n_times(m,n):
    if m < 1:
        return ""
    else:
        if type(m) != int:
            return "Wrong Type!"
        else:
            return str(n)*m

print(n_times(1,"ok"))
print(n_times(3,"times"))