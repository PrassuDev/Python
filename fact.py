print("25331A05K2")
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

def fact_rec(n):
    if n == 0 or n == 1:
        return 1
    return n * fact_rec(n - 1)

n = int(input("Enter a number: "))

if n < 0:
    print("Factorial is not defined")
else:
    print("Without Recursion:", factorial(n))
    print("With Recursion:", fact_rec(n))
