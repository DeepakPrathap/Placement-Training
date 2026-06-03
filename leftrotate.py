list=[1,2,3,4,5,6,7]
j=list.pop(0)
list.append(j)
print(list)

#OR

l=[1,2,3,4,5,6,7]
temp=l[0]
for i in range(len(l)-1):
    l[i]=l[i+1]
l[-1]=temp
print(l)
