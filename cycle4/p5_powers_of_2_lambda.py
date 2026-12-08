n = int(input("Enter the number of terms:"))
p = list(map(lambda x: 2 ** x, range(n)))
print("Powers of 2:", p)
