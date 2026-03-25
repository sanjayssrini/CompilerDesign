t = {}
loc = 0
n = int(input("Enter Number of Statements:"))

for _ in range(n):
    s = input().replace(';','').strip()
    l,r = s.split('=')
    if l not in t:
        t[l] = ['id', None, loc]
        loc += 1
    try:
        val = eval(r)
    except:
        val = None
    t[l][0] = type(val)
    t[l][1] = val

print("Symbol Table:\nName Type Value Addr")
for i in t:
    x = t[i]
    print(i,x[0],x[1],x[2])
