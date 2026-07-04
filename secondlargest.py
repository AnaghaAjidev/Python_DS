l=map(int,input().split())
smax=0
max=0
for i in l:
    if i>max:
        smax=max
        max=i
    elif i>smax and i!=max:
        smax=i
print(smax)