#WAP to display content from a text file
f = open("demo1.txt")

print("using read():");
print(f.read())

f.seek(0)
print("using read(10) for first 10 characters:")
print(f.read(10))

f.seek(0)
print("read single line:")
print(f.readline())

f.seek(0)
print("read multiple lines:")
for x in f:
  print(x)

f.close()