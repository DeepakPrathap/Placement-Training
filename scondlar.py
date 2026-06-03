l=[5,4,3,2,3,3,3,3,3,4,4,4,]
maxs=0
for i in l:
   if l.count(i)>maxs:
       maxs=l.count(i)
       c=i
print(c)       
#OR
l=[1,2,2,2,2,3,3,4,4,4,5,5]
d={}
for i in l:
	if i not in d:
		d[i]=1
	else:
		d[i]+=1
print(d)
m1=0
m2=0
for i in d:
    if d[i]>m1:
        m2=m1
        m1=d[i]
    elif d[i]>m2 and d[i]!=m1:
        m2=d[i]
keys = [k for k, v in d.items() if v == m2]
print(keys)