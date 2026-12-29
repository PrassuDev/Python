print("ROLL NO :25331A05K2")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b and a > c:
    maximum = a
elif b > c:
    maximum = b
else:
    maximum = c

if a < b and a < c:
    minimum = a
elif b < c:
    minimum = b
else:
    minimum = c

print("Maximum number =", maximum)
print("Minimum number =", minimum)
