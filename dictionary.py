alien_o = {'color': 'green','points':5}
print(alien_o['color'])
print(alien_o['points'])
message = input('what is your name')
print(message)
print('welcome to my home')
good = ['mercy','beautify']
print(good)
 
languages = {
  'jen': 'python',
  'sarah': 'c',
  'edwar': 'Ruby'
 }
language = languages['sarah'].title()
print(f'sarah favorite language is {language}')

user_0 = {
    'username': 'Daniel',
    'first': 'Dan',
    'last' :  'Femi',
}
for key, value in user_0.items():
    print(f"\nkey:{key}")
    print(f"value:{value}")

    favourit_food = {
        'david': 'indomie',
        'daniel': 'Eba',
        'Blessing': 'Egusi'
    }
    for name, language in favourit_food.items():
        print(f"{name.upper()}'s  food is {language.title()}.")


friends = ['gideon','salman','larry']
for name in favourit_food.keys():
    print(name.title())
    if name in friends:
        language = favourit_food[name].title()
        print(f"\t{name.title()}, I see you love{language}")
favourit_clothes = {
        'david': 'indomie',
        'daniel': 'Eba',
        'Blessing': 'Egusi'
    }
print('the following languages have been mentioned:')
for favorite in favourit_clothes.values():
    print(favorite.title())