l=[2,1,3,2,4,5,6,6,6,1,2,4,3,4,1]  
k=int(input())
# m=0 #max cost                 #O(n*k)
# for i in range(len(l)-k+1):
#     s=0  #sum
#     for j in range(i,i+k):
#         s=s+l[j]
#     m=max(m,s)
# print("highest cost:",m)

s=sum(l[:k])
m=s
for i in range(1,len(l)-k+1):
    s=s-l[i-1]+l[i+k-1]
    m=max(m,s)
print("highest cost:",m)




