#n=5 o/p= 1 2 3 4 5 4 3 2 1
def fun(n,m=0):
    if n==m:
        return
    print(m+1,end=" ")
    fun(n,m+1)
    print(m+1,end=" ")
n=5
fun(n)