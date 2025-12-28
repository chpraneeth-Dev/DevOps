l1 = [5,2,8,7,41,36,8,0]
print("no.of elements:",len(l1))
print("41 in l1?:",41 in l1)
res = 41 not in l1
print("41 not in l1?:",res)
print("Maximum element in l1:",max(l1))
print("Mininmum element in l1:",min(l1))
print("Sum of elements in l1:",sum(l1))
s = sorted(l1)
print("Sorted list is:",s)
print("Is l1 have atleast one zero:",any(l1))
print("Is l1 have no zero:",all(l1))
