n=int(input("enter the times"))
li=[1,2,3,4,5]
l=len(li)
for i in range(n):
	j=li.pop(0)
	li.append(j)
print(li)