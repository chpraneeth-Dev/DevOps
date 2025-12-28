class Person:
    def __init__ (self,name,age):
        self.name = name
        self.age = age
    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)

class Teacher(Person):
    def __init__ (self,name,age,exp):
        Person.__init__(self,name,age)
        self.exp = exp
    def display_data(self):
        Person.display(self)
        print("Experience:",self.exp)

P = Person("praneeth",22)
P.display()
T = Teacher("chp",33,10)
T.display_data()
