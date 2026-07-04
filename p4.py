l1=[1,4,7]
l2=[2,3,4,5,6]
l3=[]
i,j=0,0
while i<len(l1) and j<len(l2):
    if l1[i]<l2[j]:
        l3.append(l1[i])
        i+=1
    else:
        l3.append(l2[j])
        j+=1

while i<len(l1):   #to get remaining elements
    l3.append(l1[i])
    i+=1
while j<len(l2):
    l3.append(l2[j])
    j+=1
print(l3)
