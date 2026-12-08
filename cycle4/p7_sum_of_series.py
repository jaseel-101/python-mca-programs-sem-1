n = int(input("Enter the number of terms:"))
sum = 0
f = 1

for i in range(1, n + 1):
    f = f * i
    sum = sum + (i ** i) / f

print("Sum of the series is", sum)
