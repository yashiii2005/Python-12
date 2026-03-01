'''
f=open('twen.txt','r')
dt=f.readlines()
print(dt[3])
'''
def success():
    a=open('twen.txt')
    d=a.readlines()
    s=0
    for i in d:
        p=i.split(' ')
        for r in p:
            if r=='she':
                s+=1
    print(s)
success()

