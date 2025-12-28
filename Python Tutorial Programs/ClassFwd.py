class Forward:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def display_age(self):
        print("Age:",self.age)
    def display(self):
        print("Name:",self.name)
        self.display_age()

ob = Forward("chp",22)
ob.display()
