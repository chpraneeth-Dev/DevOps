
import sys

# total arguments
n = len(sys.argv)
print("Total arguments passed:", n)

# Arguments passed
print("\nName of Python script:", sys.argv[0])

# Addition of numbers
Sum = 0
for i in range(1, n):
	Sum += int(sys.argv[i])

print("\n\nResult:", Sum)
