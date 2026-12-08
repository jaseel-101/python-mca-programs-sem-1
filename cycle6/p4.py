
file1 = open("a.txt", "r")
file2 = open("b.txt", "w")

lines = file1.readlines()

for i in lines:
	print(i)

for i in range(len(lines)):
    if i % 2 == 0:
        file2.write(lines[i])
file1.close()
file2.close()
print("-----------")
print("-----------")
file3=open("b.txt","r")
lines2=file3.readlines()
for i in lines2:
	print(i)

file3.close()
