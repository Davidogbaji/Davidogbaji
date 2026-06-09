x=6
y=3
print(x+y)
cars= ['bez', 'gwagon','bike']
for car in cars:
    if car == 'gwagon':
        print(car.upper())
    else:
        print(car.title())

age= 17
if age >= 18:
    print('you are old enough to vote')

else:
    print('wait till next year')

    age = 20
    if age < 4:
        price = 0
    elif age < 18:
        price = 40

    else:
        price = 20
    print(f"Your admission cost is ${price}.")

    Admins=['Malam','Musa', 'Alhaji']
    for admin in Admins:
        if admin == 'Musa':
            print('Good morning sir')
        else:
            print(f"Good morning {admin}")

    print('I welcome you all')

    