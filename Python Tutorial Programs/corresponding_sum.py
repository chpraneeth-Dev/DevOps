l1 = [int(i) for i in input().split()]
l2 = []
for i in l1[::-1]:
    l2.append(i)
l3 = []
for i in range(len(l1)):
    l3.append(l1[i]+l2[i])
print(l3)
