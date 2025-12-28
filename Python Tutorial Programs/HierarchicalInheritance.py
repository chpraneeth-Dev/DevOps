class Person:
    def	 __init__ (self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print("NAME : ", self. name)
        print("AGE : ", self.age)
class Teacher(Person):
    def	__init__ (self, name, age, exp, r_area):
        Person.__init__ (self, name, age)
        self.exp = exp
        self.r_area = r_area
    def displayData(self):
        Person.display(self)
        print("EXPERIENCE	", self.exp)
        print("RESEARCH AREA : ", self.r_area)
class Student(Person):
    def	__init__(self, name, age, course, marks):
        Person.__init__ (self, name, age)
        self.course = course
        self.marks = marks
    def displayData(self):
        Person.display(self)
        print("COURSE : ", self.course)
        print("MARKS:",self.marks)

T = Teacher("chp",33,10,'Python')
T.displayData()

S = Student("vignesh",22,'Python',88)
S.displayData()

print("T is Teacher:",isinstance(T, Teacher)) #True
print("Teacher is a subclass of Person", issubclass(Teacher, Person)) #True
