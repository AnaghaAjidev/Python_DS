l=[1,2,3,4,5,6,6]
l.append(7)
print(l)

l.extend([8,9,10])
print(l)

l.insert(2,12)
print(l)

l.pop(1)
print(l)
l.remove(4)
print(l)
# l.remove(44)
# print(l)

l2=[1,2,3,4,5,5,5,5,6]
l2.remove(5) # removes the first occurrence of 5
print(l2)

l2.clear()

l.sort()
print(l)

l.reverse()
print(l)

print(l.count(6))

print(l.index(5))

l3=l.copy()
print(l3)

