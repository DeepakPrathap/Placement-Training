pas=input("enter the passwod:")
l,u,d,s=0,0,0,0
l=len(pas)
for i in range(l):
    if pas[i].isalpha():
        if pas[i].islower():
            l+=1
        else:
            u+=1
    elif pas[i].isdigit():
        d+=1
    elif pas[i]==" ":
        break    
    else:
        s+=1                

if(s!=0 and u!=0 and l!=0 and d!=0):
    print("valid")
else:
    print("invalid")                    
