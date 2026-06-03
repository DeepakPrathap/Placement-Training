l=[1,2,3,4,5]
le=len(l)
temp=l[le-1]
for i in range(le-1, 0, -1):
    l[i]=l[i-1]
l[0]=temp
print(l)    