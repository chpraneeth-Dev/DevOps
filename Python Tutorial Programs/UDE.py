class NegativeAgeError(Exception):
    pass
try:
    age= 10

    if age<0:
        raise NegativeAgeError
    else:
        print("Age is:")
        print(age)

except NegativeAgeError:
    print("Input Correct age.")
