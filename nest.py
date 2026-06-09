alien_0 = {'color': 'green','points':5}
alien_1 = {'color': 'green','points':10}
alien_2 = {'color': 'green','points':10}
alien_0['x_position'] = 0

aliens = [alien_0, alien_1, alien_2]
for alien in aliens:
    print(alien)
for alien_number in range(30):
    new_alien =  {'color': 'green','points':10}
    aliens.append(new_alien)
    for alien in aliens[:5]:
        print(alien)
print("...")

favorite_languages = {
    'jen': ['python', 'ruby'],
    'david':[ 'C']
}
for name, languages in favorite_languages.items():
    print(f"\n{name.title()} 's favorite languages are:")
    for language in languages:
        print(f"{language.title()}")
        #dictionary in dictionary#
    users = {
        'aeinstein': {
            'first': 'albert',
            'last':  'ogbaji',
            'place': 'cross river'
        },
        'Daniel': {
            'first': 'marie',
            'last':  'ok',
            'place': 'paris',
        },
    }
    for username, user_info in users.items():
        print(f"\nUsername: {username}")
        full_name = f"{user_info['first']} {user_info['last']}"
        place = user_info['place']
        print(f"\tfull name: {full_name.title()}")
        print(f"\tplace: {place.title()}")

    david = {'age': 20, 'color': 'yellow'}
    print(f"Dave is now {david['age']}")

    david['age'] = 30
    print(f"Dave is now {david['age']}")
    del david['age']
    print(david)

    #input functions

    message = input('tell me something, and I will repeat it back to you:')
    print(message)

    name = input("place enter your name: ")
    print(f"\nWELL DONE JOB ,{name}")
    