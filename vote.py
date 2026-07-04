n=int(input())
vote=list(map(int,input().split()))
age=list(map(int,input().split()))
c=[0]*max(vote)
for i in range(n):
    if age[i]>=18:
        c[vote[i]-1]+=1
print("Valid votes:",c)
# max=0
# for i in c:
#     if c[i] > max:
#         max=c[i]
# print("Winner:",max)
temp=sorted(c,reverse=True)
if temp[0]==temp[1]:
    print("Tie:",-1)
else:
    print("Winner:",c.index(temp[0])+1)