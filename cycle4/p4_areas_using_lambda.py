sq = lambda s: s * s
rect = lambda l, b: l * b
tri = lambda b, h: 0.5 * b * h

s = int(input("Enter the side of square:"))
print("Area of square:", sq(s))

l = int(input("Enter the length of rectangle:"))
b = int(input("Enter the breadth of rectangle:"))
print("Area of rectangle:", rect(l, b))

b = int(input("Enter the base of triangle:"))
h = int(input("Enter the height of triangle:"))
print("Area of triangle:", tri(b, h))
