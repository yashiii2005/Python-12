a=open('twen.txt')
f=a.readlines()
for r in f:
    if r[0]=='s' or r[0]=='b':
        print(r)
