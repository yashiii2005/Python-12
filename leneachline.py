def count():
    f=open('twen.txt')
    d=f.readlines()
    l=len(d)
    print(l)
    for i in range(l):
        wd=d[i].split(' ')
        s=0
        for r in wd:
            s+=1
        print('len of ', i , ' is ',s)
    f.close()
count()
