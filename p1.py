l=input("enter elements:").split()
# l1=set(l)
# print(list(l1))
l1=[]
for i in l:
    if i not in l1:
        l1.append(i)
print(l1)