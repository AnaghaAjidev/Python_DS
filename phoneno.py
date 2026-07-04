# phone = input("Enter phone number: ")
# c = ""
# for i in phone:
#     if i not in c:
#         print(i, ":", phone.count(i))
#         c += i

l=[9,8,9,5,2,4,9,7,0,5]   #hash map for frequency of each digit
hash=[0]*10
for i in l:
    hash[i]+=1
print(hash)

l=[9,8,9,5,2,4,9,7,0,5]   #dictionary for frequency of each digit
d={}
for i in l:
    if i in d:
        d[i]=+1
    else:
        d[i]=1
print(d)





