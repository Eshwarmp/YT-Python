import time
print("!!!!!!!! Welcome To Kaun Banega Crorepathi !!!!!!!")
name = input("Enter your name: ")
while True:
    print("MENU")
    print("1.Rules and Instructions\n2.Start the game")
    x = int(input("Select one option: "))
    match x:
        case 1:
            print("The Rules and Instructions are:\nEach question has only one correct option and there will be no " \
            "negative marking.\nThis is the pre-premier round" \
            ". Therefore, there will be no helplines are available\nSelect Option 2 for start the game.")
            (time.sleep(7))
        case 2:
            print("Let's start the game!")  
            (time.sleep(1.5))
            print("All the best,",name)  
            print("There are Five Questions in total: ")
            ques = ["Questions","Who is the first ever Indian batsman to hit a" 
                    " century in IPL?", "Who is the only criceter have three double centuries"
            " in One-Day-International format?","Who is the current Indian Men's Test Cricket team Captain?","Who "
            "is the only man to hit 100 centuries in the cricket?","Who is the Indian Cricketer"
            " who got \"Sir\" title from England?"]
            options = [["Answers"],["A. Suresh Raina", "B. Virat Kohli", "C. Manish Pandey", "D. Rohit Sharma"],
                       ["A. AB De Villiers","B. Rohit Sharma","C. Virender Sehwag","D. Martin Guptill"],
                       ["A. Virat Kohli", "B. Rohit Sharma", "C. Shubman Gill", "D. Surya Kumar Yadav"],
                       ["A. Sachin Tendulkar","B. Jacque Kallis", "C. Joe Root", "D.Virat Kohli"],
                       ["A. M.S. Dhoni","B. Sachin Tendulkar", "C. Ravindra Jadeja","D. Rahul Dravid"]]
            correct = ["Correct","C","B","C","A","C"]
            cash=0
            for i in range(1,len(ques)):
                if(i==(len(ques)-1)):
                    print("\nThe last question of the game, best of luck\nAnd here we go")
                    time.sleep(2)
                print("\nQuestion Number",i,"is\n",ques[i])
                time.sleep(4)
                print("Options are:\n",options[i])
                # print("Select your option:")
                time.sleep(1.25)
                opt = input("Enter your option: ").upper()
                time.sleep(1.2)
                print("         Loading....")
                if(i==(len(ques)-1)):
                    time.sleep(1)
                    print("Loading...",end=" ")
                    time.sleep(1)
                    print("Loading...",end=" ")
                    time.sleep(1)
                    print("Loading...")
                time.sleep(3)
                if (opt==correct[i]):
                    print("Great! It's a Correct Answer")
                    time.sleep(1)
                    cash+=5000
                    if(i==(len(ques)-1)):
                        time.sleep(1.18)
                        print("Hurray! You won the game..")
                        print("Congrats! You answered all questions correctly..")
                    print(f"You got cash prize of \u20B9{(cash):.2f}")
                    time.sleep(1.2)
                   
                else:
                    print("OOPS!, You entered Wrong answer." \
                    "\nBetter Luck Next Time")  
                    if(i==(len(ques)-1)):
                        print("Almost there, Tough luck and Well played")
                    print("Thanks for participating.")
                    print("The amount you won is",cash)
                    print("Successfull execution of the program!")
                    break
                
            break   

        case _:
            print("Enter the correct option:")  
# print("Successfull execution of program....") 
time.sleep(3)
print("\nFinal Summary:")
print("Name: ",name)
print("Total number of questions: ",len(ques)-1)
print(f"Cash Prize \u20B9{(cash):.2f}")   

           