x = int(input('Enter X: '))
y = int(input('Enter Y: '))

a = []
for i in range(x):
    r = []
    for j in range(y):
        r.append(i*j)
    a.append(r)

print(a)