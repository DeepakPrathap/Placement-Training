l=list(map(int,input().split()))
k=int(input("enter the number of books to be taken"))
i=1
maxs=0
while(i<len(l)-2):
    s=l[i-1]+l[i]+l[i+1]
    if(s>maxs):
        maxs=s
    i+=1
print(maxs)    