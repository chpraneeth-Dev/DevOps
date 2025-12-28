t1 = (1,2,'a',"chp")
t2 = 1,3,4
print(type(t2))
print(t1)
'''
print("Accessing tuple element wise:")
for i in t1:
    print(i)
'''
print(t1[::-2])
t1[2] = 5 #tuple is immutable
print(t1)

del t1[5] # compilation error

del t1 #valid
