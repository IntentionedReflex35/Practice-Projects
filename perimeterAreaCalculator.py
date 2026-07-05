# PERIMETER AND AREA OF A RECTANGLE
print("Perimeter & Area Calculator")
print("Enter the width for the rectangle: ")
width = float(input())

print("Enter the length for the rectangle: ")
length = float(input())

perimeter = (2 * width) + (2 * length)
area = width * length
print("-" * 60)
print(f"Area of the rectangle: {area}")
print()
print(f"Perimeter of the rectangle: {perimeter}")
