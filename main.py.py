
print ("Enter R or Rock for rock: ")
print ("Enter P or Paper for Paper: ")
print ("Enter S or Siccor for Siccor: ")
print ("")
your_score = 0
computer_score = 0
rounds = 0

while(rounds <= 5):
    #First we have to find the computers choice
    import random
    computer = random.choice ([-1 , 0 , 1])

    #Now we are gonna find our choice
    youstr = input("Enter Your choice: ")
    youDict = {"r":-1 , "rock":-1 , "p":0 , "paper":0 , "s":1 , "siccsor":1} 
    reversedDict = {-1:"r" ,-1:"rock" , 0:"paper" , 0:"p" , 1:"s" , 1:"siccsor" }

    if (youstr.lower() not in youDict):
        print("UNrecognized")
    else:
        you=youDict[youstr.lower()]

        print(f"Your choice is {reversedDict[you]}\nThe computer's choice is {reversedDict[computer]}")
        print("")

        #Now we find the result
        if (computer==you):
            print ("Its a Draw!!!")
        else:
            if (computer==-1 and you==0):
                print ("You Win Congragultions!!!")
                your_score =1+your_score
            elif (computer==-1 and you==1):
                print ("You Lost Better Luck next Round..")
                computer_score = 1+computer_score

            elif (computer==0 and you==-1):
                print ("You Lost Better Luck next Round..")
                computer_score = 1+computer_score
            elif (computer==0 and you==1):
                print ("You Win Congragultions!!!")
                your_score =1+your_score

            elif (computer==1 and you==-1):
                print ("You Win Congragultions!!!")
                your_score =1+your_score
            elif (computer==1 and you==0):
                print ("You Lost Better Luck next Round..")
                computer_score = 1+computer_score
            elif (you not in reversedDict):
                print ("Something went wrong You dint Enter the Right statement try next round")
    rounds += 1 

# Display the final scores

print("-----------------------------------------------------------------------------------------")
print (f"Your score: {your_score}")
print (f"Computer's score: {computer_score}")
print ("") 
print("-----------------------------------------------------------------------------------------")

if (your_score == computer_score):
    print ("The game Ends in a Draw")
elif (your_score > computer_score):
    print ("Congragulations Your the Winner !!!!!")
else:
    print ("You Lost Better luck next Game")
print("-----------------------------------------------------------------------------------------")