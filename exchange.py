def exchange():
    a=int(input('list length '))
    L=[]
    for i in range(a):
        L.append(int(input('integer ')))
    print('integer list = ', L)
    print('after exchanging half side elements with other half- ')
    f=(a//2)
    for q in range(0,f):
       L[q],L[q+f]=L[q+f],L[q]
    print(L)
exchange()
