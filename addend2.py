def Addend2(arr,n,m):
    t=0
    for i in range (n):
        for j in range(m):
            s=arr[i][j]
            p=s%10
            if p==2:
                t+=arr[i][j]
    print(t)

a=[[15,12,65],[72,82,2],[12,63,92]]
n=len(a)
m=len(a[0])
print(a)
Addend2(a,n,m)
