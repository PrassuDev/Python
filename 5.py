print("ROLL NO :25331A05K2")
p, t, r = input("Enter p, t, r: ").split(); p = float(p); t = float(t); r = float(r)
ch = int(input("Enter 1 choice for si, 2 for ci: "))

match ch:
    case 1:
        si = (p * t * r) / 100
        print("Simple Interest =", si)
    case 2:
        ci = p * (1 + r / 100) ** t - p
        print("Compound Interest =", round(ci, 2))
    case _:
        print("Invalid choice")
