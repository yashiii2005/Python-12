r=input('enter string')
s=list(r)
q=[]
for i in range(len(r)-1,-1,-1):
    q.append(s[i])
if s==q:
    print('yes')
else:
    print('no')
