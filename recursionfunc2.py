#if n=5 print 1 2 3 4 5 200
t,z=0,0
def fun(n):
    if n==0:
        return 200
    else:
        z=fun(n-1)
        print(n,end=" ")
        return z
n=int(input("enter the num"))     
t=fun(n)
print(t)      