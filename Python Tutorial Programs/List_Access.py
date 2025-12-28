l1 = [1,2,8,7,85,45]
#list[start:end+1:step] step or stride
print("l1[1]:",l1[1])
print("l1[1:3]",l1[1:3])
print("l1[0:5:2]",l1[0:5:2])
print("l1[-2]",l1[-2])
print("l1[::-1]",l1[::-1])
print("l1[::-2]",l1[::-2])

#updating a value in a list
l1[2]=9
print(l1)

#length of a list
print("no.of elements in the list l1:",len(l1))

#nested list
l2 = [1,2,8,7,[85,45,35]]
print("no.of elements in the list l2:",len(l2))
print("L2:",l2)

#cloning means aliasing => same memory location
l3 = l1
print("L1:",l1)
print("L3:",l3)
l3[2]=25
print("L1:",l1)
print("Type of l1 is:",type(l1))
print("memory loc. of l1:",id(l1))
print("memory loc. of l3:",id(l3))
