a=input('enter a string ')
t='!¬`£$%^&*?/;:,.<>_'
b=''
for i in a:
    if i in t:
        b+=' '
    else:
        b+=i
print(b)
