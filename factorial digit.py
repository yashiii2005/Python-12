def facdig(a):
    sf=1
    i=1
    while i<=a:
        sf*=i
        i+=1
    print('factorial of the number : ', sf)
    print()
    sd=0
    while sf>0:
        sd+=1
        sf//=10
    print('length of the factorial: ',sd,' digits')
x=int(input('enter the number '))
facdig(x)

