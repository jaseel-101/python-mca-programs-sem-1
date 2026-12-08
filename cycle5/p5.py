import graphics.rectangle as r
print("Rectangle area:",r.area(2,10))
print("Rectangle perimeter:",r.perimeter(2,10))

from graphics import circle as c
print("Circle area:",round(c.area(10),2))
print("Circle Perimeter:",round(c.perimeter(10),2))

from graphics.threeD_graphics.cuboid import area,perimeter
print("cuboid area:",area(2,10,5))
print("cuboid perimeter:",perimeter(2,10,5))

from graphics.threeD_graphics.sphere import *
print("Sphere area:",round(area(10),3))
print("Sphere perimeter:",round(perimeter(10),3))
