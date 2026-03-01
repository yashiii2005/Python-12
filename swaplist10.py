
def SWAP2BEST(ARR,SIZE):
    for i in range(SIZE):
        s=len(ARR[i])
        for j in range(s):
            if ARR[i][j]%10==0:
                if j==(s-1):
                    ARR[i][j]=ARR[i+1][0]
                else:
                    ARR[i][j]=ARR[i][j+1]
    print(ARR)
a=[[1,20,3],[80,2,87],[40,61,20],[31,90,22]]
b=len(a)
SWAP2BEST(a,b)
