#3.pattern->  num=21342
#	     2^5+1^4+3^3+4^2+2^1
#ans:-
num = int(input("Enter a number: "))
num2=0
while num!=0:
    digit=num%10
    num2=num2*10+digit
    num=num//10
print(num2)
l=len(str(num2))
s = 0
while num2 != 0:
    digit = num2 % 10
    s=s+digit**l
    l=l-1
    num2 //= 10
print(s)

