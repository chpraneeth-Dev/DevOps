import os 
import shutil
print("String format :",os.getcwd())#getting current work dir.
os.mkdir('new_dir') #creating a new directory
src = 'D:\Python Tutorial Programs\list_methods.py'#c:/prog/a.txt
print(os.path.getsize(os.getcwd()))
dst = r'D:\Python Tutorial Programs\new_dir\list_methods.py'
print(os.path.isdir(dst))#checking whether dst is a dir. or not
dest = shutil.move(src, dst) 
os.chdir("D:/Python Tutorial Programs/new_dir/")#changing dir.
print("Current directory :", os.getcwd())
#os.rmdir(dst)