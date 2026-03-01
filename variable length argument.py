def checkk(*y):
    for x in y:
        if x.isalpha():
            print(x,"is an alphabet")
        elif x.isdigit():
            print(x,"is a digit")
        else:
            print(x,"is a special character")
checkk('y', '45' , '*')

