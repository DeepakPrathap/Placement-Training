nums=[2,1,3,4,5,1,8,6,7]
k=10
l,r=0,0
if k<=1:
    print("not possible")
le,p=0,1    
while(r<len(nums)):
    p*=nums[r]
    while p>=k:
        p//=nums[l]
        l+=1
    le+=r-l+1
    r+=1
print(le)       