def oddarr(a,b):
    for i in a:
        if i in b:
            continue
        else:
            print('odd element: ',i)
x=[7,5,8,3,6,3,5]
y=[3,5,3,7,8,1,5,6]
oddarr(y,x)
