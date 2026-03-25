code = input("Enter code: ")
expr = {}
opt = ""

for line in code.split(';'):
    if '=' not in line:
        continue

    var, val = line.split('=')
    var, val = var.strip(), val.strip()

    try:
        val = str(eval(val))
    except:
        pass

    if val in expr:
        opt += var + "=" + expr[val] + ";\n"
    else:
        expr[val] = var
        opt += var + "=" + val + ";\n"

print("\nOptimized Code:\n" + opt)