def isprime(n):
    if n < 2:
        return False
    for i in range(2, int(n / 2) + 1):
        if n % i == 0:
            return False
    return True


n = int(input("Enter the value of n:"))
c = 0
num = 1

while c < n:
    num += 1
    if isprime(num):
        c += 1

print("Prime number at position", n, "is", num)
