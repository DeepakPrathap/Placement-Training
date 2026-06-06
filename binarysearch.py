l=[1,3,5,6,7,8,10,12,13,15]
element=14
low=0
high=len(l)-1
while(low<=high):
    mid=(low+high)//2
    if l[mid]==element:
        print("yes")
        break
    elif l[mid]>element:
        high=mid-1
    else:
        low=mid+1
else:
    print("no")            