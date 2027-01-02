print("25331A05K2")
def prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def prime_rec(n, i=2):
    if n <= 1:
        return False
    if i * i > n:
        return True
    if n % i == 0:
        return False
    return prime_rec(n, i + 1)

n = int(input("Enter a number: "))
print("Without Recursion:", prime(n))
print("With Recursion:", prime_rec(n))
