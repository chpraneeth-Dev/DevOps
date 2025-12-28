#WAP to write data to a file and display it by reading the same file
f = open("demo2.txt", "w")
f.write("Now the file has more content!\nwelcome to files")
f.close()

#open and read the file after the appending:
f = open("demo2.txt", "r")
print(f.read())
f.close()