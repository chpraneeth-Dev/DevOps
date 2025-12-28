n1 = int(input("Enter a number:"))
n2 = int(input("Enter another number:"))

try:
    n3 = n1/n2
    print(n3)
except:
    print("Can't divide by Zero")
else:
    print("No exception in the program")
