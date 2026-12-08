def add(*args):
    """Returns the sum of any number of integer arguments."""
    s = 0
    for i in args:
        s = s + i
    return s


print(add.__doc__)
print("Sum:", add(10, 20, 30))
print("Sum:", add(1, 2, 3, 4, 5))
print("Sum:", add(7, 8))
