def AECount():
    a=open('twen.txt')
    d=a.readlines()
    ac=0
    ec=0
    for i in d:
        for j in i:
            if j=='a':
                ac+=1
            elif j=='e':
                ec+=1
    print('occurance of a= ', ac)
    print('occurance of e= ', ec)
AECount()
