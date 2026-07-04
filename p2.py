l = input("Enter elements: ").split()
l1 = []

for i in l:
    count = l.count(i)
    if i not in l1:
        if count % 2 != 0 and count > 1:
            l1.append(i)

print(l1)
