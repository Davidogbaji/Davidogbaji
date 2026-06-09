
target_number = 40

while True:
    age_input = input("How old are you? ")
    age = int(age_input)
    
    if age == target_number:
        print(f"\nYou finally entered {target_number}! Loop ends.")
        break   # exit the loop
    elif age >= 40:
        print("\nYou are old enough to be in the meeting")
    else:
        print("\nYou are a very young boy")
    
