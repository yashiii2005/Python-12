def count(x):
    f=open('twen.txt','r')
    d=f.readlines()
    s=0
    for i in d:
        wd=i.split(' ')
        for r in wd:
            if x==r:
                s+=1
    print(s)
    f.close()
y=input('word to find- ')
count(y)
