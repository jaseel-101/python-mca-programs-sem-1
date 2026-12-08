import palindrome as p
a=input("Enter a string:")
longest=""
for i in range(len(a)):
	for j in range(i+1,len(a)+1):
		sub=a[i:j]
	if p.pal(sub) and len(sub) > len(longest):
		longest=sub
print("Longest palindrome in the sentence is",longest)
