e=int(input("enter the number of events:"))
list=map(int,input("enter the list of events:").split())
police=0
crime=0
for i in list:
    if i==-1:
        if police>0:
            police-=1
        else:
            crime+=1
    else:
        police+=i
print(crime)                    