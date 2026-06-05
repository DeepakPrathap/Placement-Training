n=int(input("enter the num"))
l=[1,2,3,4,5]
le=len(l)
for i in range(n):
    temp=l[le-1]
    for j in range(le-1,0,-1):
        l[j]=l[j-1]
    l[0]=temp
print(l)    