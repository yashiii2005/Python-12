def cl():
    a=open('twen.txt')
    d=a.readlines()
    for i in d:
        b=i.split(' ')
        for r in b:
            if r.islower():
                print(r)
cl()
