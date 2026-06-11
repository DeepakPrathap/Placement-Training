#if n=5 , print 5 4 3 2 1 ->Tail reccursion
def fun(n):
    if n==0:
        return
    else:
        print(n,end=" ")
        fun(n-1)
n=int(input("enter the num"))     
fun(n)   