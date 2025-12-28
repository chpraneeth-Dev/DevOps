class Student:
    def __init__(self,name,age):
        self.name = name
        self.__age = age
    def __display(self):
        print("Name:",self.name)
        print("Age:",self.age)
#main
std = Student("chp",23)
std.display()
