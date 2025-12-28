st = "Welcome to Python Tutorial"

#uppercase
st1 = st.upper()
print("Uppercase of the string:",st1)

#lowercase
st2 = st.lower()
print("Lower case of the string:",st2)

#swapcase
st3 = st.swapcase()
print("Swap case of the string:",st3)


#count
c = st.count('o')
print("No.of o's in the string:",c)

#length
length = len(st)
print("Length of the string:",length)

#find a character
ind = st.find('o',0,10)
print("First index of o in the string:",ind)
ind = st.rfind('o')
print("Last index of o in the string:",ind)

#ending word/character
res = st.endswith("Tution")
print("Is string ending with Tution:",res)

#checking only uppercase or not
res = st.isupper()
print("Is string uppercase:",res)

#stripping a string
str = "   Hello  "
str = str.strip()
print("After removing whitespaces:",str)

#maximum character in a string
str = "abcdze"
res = max(str)
print("Max. character in the string is:",res)

#replacing a character or word
str = str.replace('cd','dvd')
print("After replacing cd with dvd in abcdze:",str)

#splitting a string
str = "abc#def#ghi#jkl"
str = str.split('#')
print("After spliting the string:",str)

#joining a string.
delim = '@'
l1 = ["ch","praneeth","python"]
res = delim.join(l1)
print("After joining:",res)

#string formatting
st1 = "{0} {2} {1}".format("hai","are you?","how")
print("String formatting:",st1)

#splitting lines function
st1 ="hai Welcome to \n python programming"
print(st1.splitlines())
