b = input('Enter Binary: ')
l = b.split(',')

result = [] 
for i in l:
    if int(i , 2) % 5 == 0:
        result.append(i)

    print(','.join(result))