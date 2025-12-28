#WAP to delete a file 
import os
if os.path.exists('D:\Python Tutorial Programs\demo11.txt'):
  os.remove("demo11.txt")
else:
  print("The file does not exist")

#deleting a folder/directory

#import os
#os.rmdir("myfolder")