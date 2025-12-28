#WAP to copy data from a text file to another file
f = open("demo2.txt", "r")
st = f.read()
f.close()

fp = open("demo.txt","a")
fp.write(st)
fp.close()