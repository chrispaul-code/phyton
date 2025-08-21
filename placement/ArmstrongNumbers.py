n=9474
l=n
ans=0
leng=len(str(n))


while n>0:
    a=n%10
    ans+=a**leng
    n=int(n/10)

if ans==l:
    print(l," is an Armstrong number")
else:
    print(l," is not an Armstrong number")    