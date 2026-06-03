t=int(input("enter the number of test cases: "))
for i in range(t):
    n = int(input("Enter a number: "))
    i=0
    k=1
    while 1:
        if i%3!=0 and i%10!=3:
            if k==n:
                print(i)
                break
            k+=1
        i+=1    