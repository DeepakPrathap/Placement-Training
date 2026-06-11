#reduce a number to 1 by performing the given operation.
#operation1:-if number is even they can divide number by 2
#operation2:-if the umber is odd we can perform either n-1 or n+1
def fun(n):
    if n==1:
        return 0
    if n%2==0:
       return 1+fun(n//2)
    else:
        return 1+min(fun(n-1),fun(n+1))
n=int(input("enter the number"))
print(fun(n))            
