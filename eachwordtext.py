def show_words():
    a=open('twen.txt')
    d=a.readlines()
    for i in d:
        j=i.split(' ')
        for r in j:
            if len(r)>4:
                print(r, end='     ')
show_words()

