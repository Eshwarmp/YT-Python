import random
import string

while True:
    input("Press enter to generate password: ")
    total = string.ascii_letters+string.digits+string.punctuation
    letter = ''.join(random.choices(total,k=8))
    print(f"Generated Password is {letter}")
    choice = input("Press Enter again to generate, or q to quit: ").lower()
    if(choice=='q'):
        print("Good Bye")
        break
    
