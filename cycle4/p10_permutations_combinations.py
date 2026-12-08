def fact(n):
    f = 1
    for i in range(1, n + 1):
        f = f * i
    return f


def p(n, r):
    return fact(n) // fact(n - r)


def c(n, r):
    return fact(n) // (fact(r) * fact(n - r))


n = int(input("Enter the value of n:"))
r = int(input("Enter the value of r:"))
print("Permutation:", p(n, r))
print("Combination:", c(n, r))
