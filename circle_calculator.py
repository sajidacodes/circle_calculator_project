import math

print("🟢 Welcome to Circle Calculator 🟢")

radius = float(input("Enter the radius of the circle:\n"))

diameter = 2 * radius
area = math.pi * radius**2
circumference = 2 * math.pi * radius

print("\n📏 Circle Measurements:")
print(f"Radius: {radius}")
print(f"Diameter: {diameter}")
print(f"Area: {round(area, 2)}")
print(f"Circumference: {round(circumference, 2)}")
