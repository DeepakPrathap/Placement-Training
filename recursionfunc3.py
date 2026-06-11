#if n=10 print 10 8 6 4 2
def fun(n):
    if(n<2):
        return
    else:
        print(n,end=" ")
        fun(n-2)
fun(10)        