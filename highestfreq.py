l=[9,9,5,2,4,9,7,7,8]
d={}
for i in l:
    if i in d:
        d[i]+=1
    else:
        d[i]=1

max,num=0,0
smax,num1=0,0
for i in d:
    if d[i] > max:
        smax=max
        num1=num
        max=d[i]
        num=i
    elif d[i] < max and d[i] > smax:
        smax=d[i]
        num1=i
print("Highest Frequency:",max)
print("Highest element:",num)
print("Second Highest Frequency:",smax)
print("Second Highest element:",num1)