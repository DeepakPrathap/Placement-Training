#Find the longest subarray whose sum is less than or equal to k.
list=[2,1,6,2,1,2,4,7,8,1,2]
l,r,s,m=0,0,0,0
k=10
while r<len(list):
    s+=list[r]
    while s>k:
        s-=list[l]
        l+=1
    le=r-l+1
    m=max(m,le)
    r+=1
print(m)    