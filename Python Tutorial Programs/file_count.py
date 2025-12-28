
num_words = 0
num_line = 0
f = open("demo1.txt") 

for line in f:
        num_line += 1
        words = line.split()
        num_words += len(words)
print("Number of words:",num_words)
print("Number of lines:",num_line)