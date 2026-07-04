n=int(input("enter a number:"))
evensum=0
oddsum=0
sum=0

while n>0:
    rem=n%10
    sum=sum+rem
    if rem%2==0:
        evensum=evensum+rem
    else:
        oddsum=oddsum+rem
    n=n//10

print("Sum of all digits:",sum)
print("Sum of all even digits:",evensum)
print("Sum of all odd digits:",oddsum)