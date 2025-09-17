time_work = float(input('enter number of working hours per week: '))
time_salary = float(input('enter hourly rate: '))

time = 44

if time_work > time:
    salary = time * time_salary + (time_work - time) * time_salary * 1.5
else:
    salary = time_work * time_salary
print('weekly salary is: ', salary)