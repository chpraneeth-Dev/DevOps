class Demo:
    cls_var = 10 # shared among all the objects of this class

    def __init__(self,instance_var):
        self.instance_var = instance_var #no sharing among the objects of this class

    def inc(self):
        self.instance_var = self.instance_var + 1
        Demo.cls_var = Demo.cls_var + 1

    def display(self):
        print("class variable:",Demo.cls_var)
        print("instance variable:",self.instance_var)

#main

ob = Demo(25) #creating an object to the class
ob.inc()
ob.display()# 11 26
ob.inc()
ob.display()#12 27

ob1 = Demo(29)
ob1.inc()
ob1.display()#13 26
del ob1
ob1.inc()
ob1.display()#14 27
