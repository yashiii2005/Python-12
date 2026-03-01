'''S = 𝑥−𝑥23!+ 𝑥35!− 𝑥47!+ 𝑥59!− ….'''
def formu(x,p):
    sum=0
    i=1
    j=1
    while i<=p:
        rsum=1
        for r in range(1,i+1):
            rsum*=r
        if j%2==0:
            q=-(x**j)/rsum
        else:
            q=(x**j)/rsum
        sum+=q
        i+=2
        j+=1
    print('sum=',sum)
x=int(input('x value '))
p=int(input('denominator last value'))
formu(x,p)
