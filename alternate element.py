def nolist(a):
    l=[]
    for i in range(a):
        c=int(input('enter no. '))
        l.append(c)
    print(l)
    print('alternate number- ')
    p=0
    while p<a:
        print(l[p])
        p+=2
a=int(input('list length '))
nolist(a)
    
