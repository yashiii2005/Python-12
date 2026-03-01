def count():
    f=open('twen.txt')
    d=f.read()
    c=0
    for r in d:
        if r[-1]==',':
            c+=1
    print('number of times line end with(,)- ',c)
    f.close()
count()
