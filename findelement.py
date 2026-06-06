#linearsearch -> time Complexity is O(n).,so we need to use other methods
lis=list(map(int,input().split()))
e=int(input("enter the element to search"))
for i in lis:
    if i==e:
        print("yes")
        break
else:
    print("no")    
