def mullist(a,b):
    l=[]
    for i in range(a):
        ll=[]
        for j in range(b):
            ll.append(input('data '))
        l.append(ll)
    print('list= ',l)
    print('matrix format- ')
    for p in range(a):
        for q in range(b):
            print(l[p][q], end=' ')
        print()

x=int(input('length of list '))
y=int(input('length of list element '))
mullist(x,y)
