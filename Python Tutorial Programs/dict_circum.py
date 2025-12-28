circum = {}

while(True):
    r = int(input("Enter radius of a circle:"))
    if r == -1:
        break
    else:
        c = 2*3.14*r
        circum.update({r:c})
print(circum)
