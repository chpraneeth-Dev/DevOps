#WAP to merge 2 files into another file

f = open("demo2.txt", "r")
f1 = open("final.txt","w")
st = f.read()
f1.write(st)
f.close()

f = open("demo1.txt","r")
st = f.read()
f1.write(st)
f.close()

f1.close()