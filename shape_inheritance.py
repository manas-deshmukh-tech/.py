class Shape:
    def area(self):
        print("Calculating area...")
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius * self.radius
print("1. Rectangle")
print("2. Circle")
choice = int(input("Choose shape: "))
if choice == 1:
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    r = Rectangle(l, w)
    print("Rectangle Area:", r.area())
elif choice == 2:
    radius = float(input("Enter radius: "))
    c = Circle(radius)
    print("Circle Area:", c.area())
else:
    print("Invalid choice")
