current_number = 1
while current_number <= 10:
    print(current_number)
    current_number +=3

    prompt = "\nTell me something, and I will repeat it back to you"
    prompt += "\nEnter 'quit' to end the program ."

    message = ""
    while message  != 'quite':
        message = input(prompt)
        if message != 'quit':
           print(message)
    
    age = input("How old are you")
    age = int(age)

    if age >= 40:
        print("\nYou are old enoug to be in the meeting")
    else:
        print("\nYou are a very boy ")