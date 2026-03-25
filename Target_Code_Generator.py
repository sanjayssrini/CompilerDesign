n=int(input())
for _ in range(n):
    s=input().split('=')
    t=s[0]
    e=s[1]
    if '+' in e:
        a,b=e.split('+')
        print(f"MOV R1,{a}\nADD R1,{b}\nMOV {t},R1")
    elif '-' in e:
        a,b=e.split('-')
        print(f"MOV R1,{a}\nSUB R1,{b}\nMOV {t},R1")
    elif '*' in e:
        a,b=e.split('*')
        print(f"MOV R1,{a}\nMUL R1,{b}\nMOV {t},R1")
    elif '/' in e:
        a,b=e.split('/')
        print(f"MOV R1,{a}\nDIV R1,{b}\nMOV {t},R1")