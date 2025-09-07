import string
import random
import time

print("         Let's play the game of coding and decoding          ")
print("         Are you ready to code your information...     ")

def code():
    info = input("Enter your original info: ").lower()
    print(f"\nYour original version of information is \"{info}\"")
    if(len(info)>=3):
        letter = ''.join(random.choices(string.ascii_lowercase,k=3))
        letter1 = ''.join(random.choices(string.ascii_lowercase,k=3))
        encrypted = letter+info[1:]+info[0]+letter1
        # print(f"Your coded version of original information is \"{encrypted}\"")
        return encrypted
    else:
        ans = info[::-1]
        # print(f"Your coded version of original information is \"{ans}\"") 
        return ans

choice = int(input("Enter 1 to start coding your information or Enter 3 wanted decode some"
" random text: "))
if(choice==1):
    x = code()
    print(f"Your coded version of your info is \"{x}\"")
    # print("Thank you for playing the game..")


def decode():
    print(f"\nYour coded version is \"{x}\"")
    if(len(x)<=2):
        print(f"Your original information is \"{x[::-1]}\"")
        
    else:
        key = x[3:-3]
        final = key[-1]+key[:-1]
        print(f"Your original information is \"{final}\"")
    print("Thank you for playing the game..")
def decode1():
    diff = ''.join(random.choices(string.ascii_lowercase,k=random.randint(2,6)))
    add = ''.join(random.choices(string.ascii_lowercase,k=3))
    add1 = ''.join(random.choices(string.ascii_lowercase,k=3))
    tot = add+diff+add1

    if(len(diff)<=2):
        ori = tot[3:-3]
        fin = ori[::-1]
        print(f"The decoded version of random code is \"{fin}\"")
        time.sleep(3)
        # print(tot)
        print(f"For your clarification, the original info is \"{diff[::-1]}\"")
    else:
        res = tot[3:-3]
        abd = res[-1]+res[:-1]
        print(f"The decoded version of random code is \"{abd}\".")  
        time.sleep(3)
        # print(tot)
        print(f"For your clarification, the original info is \"{diff[-1]+diff[:-1]}\"")    
    exit()

if(choice==3):
    decode1()
    print("Thank you for playing the game..")
    
print("\nDo you want to decode the same info into original form: ")
print("Click 2 for decode the same or enter quit to exit: ")  
click = (input("Enter the choice for decode: ")).lower()  

if(click=="quit"):
    print("Thank you for playing the game")
    exit 

if((click)=="2"):
    decode()