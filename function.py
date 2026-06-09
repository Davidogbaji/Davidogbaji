def greeting(frist_name,Last_name):
    print(f"Good morning {frist_name} {Last_name}")
    print("welcome aboard")

greeting("Daniel", "David")
greeting("sam", " OK")

def increment(numbr, by):
    return numbr + by
print(increment(10, by =1))

def multiply(*numbers):
    total = 1
    for number in numbers:
        total *= number
    return total
print(multiply(6, 3))

def save_user(**user):
    print(user)
save_user(name='johm')
save_user(age=12)