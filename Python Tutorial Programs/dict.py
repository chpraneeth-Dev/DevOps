student = {'Name':'chp',
	   'Course':'B.Tech',
	   'Gender':'Male'
}

print(student)
#adding
student['Branch']='cse'

#single key with multiple values
student['Sub'] = ['python','M-2']
print(student)
#delete a key
del student['Gender']
print(student)

#displaying a particular key
print(student['Name'])

print("Keys:",student.keys())
print("Values:",student.values())
print("Length:",len(student))

student.setdefault("Marks","Unavailable")
student['Marks'] = 88
for k,v in student.items():
	print(k,"\t",v)

print('chp' in student['Name'])
