list=input("enter the list").split()
list2=[]
for i in list:
    if i not in list2:
        x=list.count(i)
        if x%2 !=0:
            list2.append(i)
print(list2)
