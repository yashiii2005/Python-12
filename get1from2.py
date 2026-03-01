def get1from2(fir,sec):
    al=[]
    p,q,i=0,0,0
    while i<(len(fir)+len(sec)):
        if i%2==0:
            al.append(fir[p])
            p+=1
        else:
            al.append(sec[q])
            q+=1
        i+=1
    print(al)
    
a=['a','b','c']
b=[1,2,3]
get1from2(a,b)
            
