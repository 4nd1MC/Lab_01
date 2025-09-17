lines = []

while True:
    s = input('Enter Somethings: ')
    if not s:
        break
    lines.append(s.upper())

print('\nResult: ')
for i in lines:
    print(i)