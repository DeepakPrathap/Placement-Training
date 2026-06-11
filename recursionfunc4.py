#if n=10 print 2 4 6 8 10
def fun(n):
    if n>=19:
        return
    else:
        print(n-8,end=" ")
        fun(n+2)
n=10
fun(10)        