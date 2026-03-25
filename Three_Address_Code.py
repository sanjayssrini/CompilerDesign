exp = input()
t = 1

for op in "+-*/":
    while op in exp:
        i = exp.find(op)
        a = exp[:i]
        b = exp[i+1]
        print(f"t{t}={a}{op}{b}")
        exp = exp.replace(a+op+b, f't{t}', 1)
        t += 1

print("Result =", exp)