def min_max(l1):
    a = min(l1)
    b = max(l1)
    return a,b

min,max = min_max([1,5,7,8,12,3,2])
print("Min. element in the list:",min)
print("Max. element in the list:",max)
