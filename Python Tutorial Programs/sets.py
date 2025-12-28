s1 = {1,2.3}
s2 = {1,2.3,'chp'}
print("Elements in s1:",s1)
print("Elements in s2:",s2)
'''
for i in s1:
    print("S1 --:",i)

print(s1.union(s2))
print(s1.intersection(s2))
print(s1.difference(s2))
print(s2.difference(s1))
'''
s1.update(s2)
print("Set1 Update with Set2:",s1)

s1.add(5)
print("After updating s1 with 5:",s1)

s1.add(6)
print("After updating s1 with 6:",s1)

s1.add(4)
print("After updating s1 with 4:",s1)

s1.remove(1)
print("Removing 5:",s1)

s1.discard(-12)
print("Discard:",s1)

print(s2.issubset(s1))

s3 = {'a','z','b'}
print("Max:",max(s3))
