age = input("How old are you")
age = int(age)
if age >= 40:
        print("\nYou are old enoug to be in the meeting")
else:
        print("\nYou are a very small boy ")


number = input("Enter a number, and i will tell you if it is a multiple of 10")
number = int(number)

if number % 10 ==0:
      print(f"\n the number is a multiple of 10")

else:
      print(f"\n the number is not a multiple of 10")
prompt = "nplease enter the name of a city you have visited:"
prompt += "\n(Enter 'quit' when you are finished.)"
while True:
       city =input(prompt)
       if city .strip().lower() == 'quit':
              break
       else:
              print(f"I would love to go to {city.title()}")
 
# and an empty list to hold confirmed users.
unconfirmed_users = ['alice', 'brian', 'candace']
confirmed_users = []

# Verify each user until there are no more unconfirmed users.
# Move each verified user into the list of confirmed users.
while unconfirmed_users:
    current_user = unconfirmed_users.pop()
    print(f"Verifying user: {current_user.title()}")
    confirmed_users.append(current_user)

# Display all confirmed users.
print("\nThe following users have been confirmed:")
for confirmed_user in confirmed_users:
    print(confirmed_user.title())