print("ROLL NO :25331A05K2")
n = int(input("Enter the range: "))

even = 0
odd = 0

for i in range(1, n + 1):
    if i % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1

print("Number of even numbers =", even)
print("Number of odd numbers =", odd)
