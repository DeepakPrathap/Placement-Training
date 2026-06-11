#if n=5 print 10 8 6 4 2 4 6 8 10
def fun(n):
    if n==0:
        return
    if n%2==0:
        print(n,end=" ")
    fun(n-1)
    if n%2 ==0 and n>3:
        print(n,end=" ")
n=10
fun(n)            