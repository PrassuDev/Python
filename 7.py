base = int(input("Enter the base number: "))
exp = int(input("Enter the exponent: "))

power = 1

for i in range(exp):
    power = power * base

print("Power =", power)