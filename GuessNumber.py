import random
import time
print("Welcome to number guessing game: ")
name = input("Enter your name: ")
print("Hey, I am thinking of a number in between 1 to 100")
print("You have 7 tries to guess the number:")
print(f"All the best {name}!")
key = random.randint(1,100)
attempt=0
score = 100
for i in range(1,8):
    print("\nAttempt",i)
    guess = int(input("Enter your guess: "))
    attempt+=1
    if(i==1 and guess==key):
        print("Well, you guessed correctly in your first attempt.\nYour Score is 100.\n")
        print("     Summarry        ")
        print("Name: ",name)
        print("Attempt: ",attempt)
        print("Score: ",100) 
        time.sleep(5)       
        break
    if(i==7 and guess!=key):
        print("You guessed it wrongly.\nOOPS! You lost the game.\nYour Score is 0\n")
        print("       Summarry        ")
        print("Name: ",name)
        print("Attempt: ",attempt)
        print("Score: ",0) 
        time.sleep(5)
        break
    if(guess==key):
        print("You guessed the number correctly in",attempt,"tries.")
        print("Your score is",100-(i*10),"\n")
        print("       Summarry        ")
        print("Name: ",name)
        print("Attempt: ",attempt)
        print("Score: ",100-(i*10)) 
        time.sleep(5)
        break
    elif(key-5<guess<key):
        print("\"You are almost there\"")
    elif(key+5>guess>key):
        print("\"You are almost there\"")    
    elif(guess<key):
        print("Enter greater number")
        
    elif(guess>key):
        print("Enter lower number")  

       
           
        
        
    