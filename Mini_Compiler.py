t = {}
loc = 0
n = int(input("Enter Number of Statements:"))

print("\n--- Lexical Analysis ---")
tokens = []

statements = []
for _ in range(n):
    s = input().replace(';','').strip()
    statements.append(s)

    for ch in s.replace('=', ' = ').replace('+', ' + ').split():
        if ch.isalpha():
            tokens.append(("ID", ch))
        elif ch.isdigit():
            tokens.append(("NUM", ch))
        else:
            tokens.append(("OP", ch))

print(tokens)

print("\n--- Parsing ---")
for s in statements:
    l, r = s.split('=')
    print("Valid:", l.strip(), "=", r.strip())

print("\n--- Symbol Table ---")
for s in statements:
    l,r = s.split('=')
    if l not in t:
        t[l] = ['id', None, loc]
        loc += 1
    try:
        val = eval(r)
    except:
        val = None
    t[l][0] = type(val).__name__
    t[l][1] = val

print("Name Type Value Addr")
for i in t:
    x = t[i]
    print(i, x[0], x[1], x[2])

print("\n--- Intermediate Code ---")
for s in statements:
    l, r = s.split('=')
    if '+' in r:
        a, b = r.split('+')
        print("t1 =", a.strip(), "+", b.strip())
        print(l.strip(), "= t1")
    else:
        print(l.strip(), "=", r.strip())