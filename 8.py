import math

print("1. Right-Angled Triangle")
print("2. Equilateral Triangle")
print("3. Isosceles Triangle")
print("4. Scalene Triangle")
print("5. General (Base & Height)")

choice = input("Enter choice (1-5): ")

match choice:
    case "1":
        a = float(input("Enter base: "))
        b = float(input("Enter height: "))
        print("Area:", 0.5 * a * b)

    case "2":
        a = float(input("Enter side: "))
        print("Area:", (math.sqrt(3) / 4) * (a**2))

    case "3":
        a = float(input("Enter equal side: "))
        b = float(input("Enter base: "))
        print("Area:", (b / 4) * math.sqrt(4 * (a**2) - (b**2)))

    case "4":
        a = float(input("Enter side a: "))
        b = float(input("Enter side b: "))
        c = float(input("Enter side c: "))
        s = (a + b + c) / 2
        print("Area:", math.sqrt(s * (s - a) * (s - b) * (s - c)))

    case "5":
        b = float(input("Enter base: "))
        h = float(input("Enter height: "))
        print("Area:", 0.5 * b * h)

    case _:
        print("Invalid choice")
