l1 = []  #empty list
l1 = [1,2,3,5,10]
print("The elements in the list are:",l1)
print("Accessing element wise:")
count = 0
for ele in l1:
    print("The element ",count," is :",ele)
    count = count+1
print("Accessing element wise using range..")
for i in range(len(l1)):
    print("The element ",i," is:",l1[i])
print("Accessing element wise using Enumeration..")
for i,ele in enumerate(l1):
    print("The element ",i," is:",ele)
