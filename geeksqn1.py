def check(n):   #reduce the no to 1 
    if n==1:
        return 0
    elif n%2==0:
        return 1+check(n/2)
    else:
        return 1+min(check(n-1),check(n+1))

n=15
print("No of steps:",check(n))