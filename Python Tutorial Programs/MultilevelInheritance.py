class Person:
	def __init__(self,Name):
		self.Name = Name
	def name(self):
		print("Name:",self.Name)
class Teacher(Person):
	def __init__(self,Name,qual):
		Person. __init__(self,Name)
		self.qual = qual
	def Qualification(self):
		print("Qualification:",self.qual)
class HOD(Teacher):
	def __init__(self,Name,qual,exp):
		Teacher. __init__(self,Name,qual)
		self.exp = exp
	def experience(self):
		print("Experience:",self.exp)

hod = HOD("chp","M.Tech",10)
hod.name()
hod.Qualification()
hod.experience()
