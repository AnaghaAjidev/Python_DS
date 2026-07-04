l=list(map(int,input().split()))
n=len(l)
j=-1
temp=0
for i in range(n//2):
    temp=l[i]
    l[i]=l[j]
    l[j]=temp
    j-=1
print(l)