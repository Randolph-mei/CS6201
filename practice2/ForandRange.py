total = 0
for i in range(0,11):
    total += i
print(total)

'''在 for循环中，range（n）就表示了从0到n
range（start，stop）中会显示start，但是只会到stop的前一项停止，所以用这个就需要stop+1来显示stop
还有range（start，stop，step），开始是start，结束是stop-1，每一项是前一项加上step，例如range（10,5,-2）就会显示10,8,6这几项
'''
