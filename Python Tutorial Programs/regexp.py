import re

txt = "The rain in Spain"
x = re.findall("rain", txt)
print(len(x))

s = 'GeeksforGeeks: A computer science portal for geeks'
match = re.search('portal', s)
print('Start Index:', match.start())
print('End Index:', match.end())

print(re.split('\W+', 'On 22nd Jan 2023, at 11:02 AM'))

print(re.sub('AND', ' & ', 'Baked Beans and Spam',
             flags=re.IGNORECASE))
             
t = re.subn('oo', '~*', 'Subject has a very good book already',flags=re.IGNORECASE)
print(t)
print(len(t))
