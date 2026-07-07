import random # a module
print()
print("----- W E L C O M E  U S E R ! ! ------")
print()
print("Rules: You have to enter your choice among ROCK ,PAPER and SCISSORS.")

score=0 #initial score
count=0 #how many times user plays a game
tie=0 #to count number of ties'

while(True):
    #asking the input
    print() #making output clean!!
    user = input("Enter your choice here: ")

    #taking computer's random choice
    computer=random.choice(["rock","paper","scissors"])

    #checking if user entered valid choice
    if user.lower() not in ["rock","paper","scissors"]:
        print("Invalid input! Try again")
        quit()

    #concluding if is a win, lose or a tie:

    if(user.lower()==computer):
        print(f"It's a tie! Both chose {computer}.")
        tie+=1
        #asking if user wants to play again?
        play_again= input("Wanna play again??: ")
        if (play_again.lower()=="no"):
            break
        else:
            count+=1

    elif(user.lower()=="rock"and computer=="scissor"):
        print("User won! The computer chose scissor")
        score+=1
        #asking if user wants to play again?
        play_again= input("Wanna play again??: ")
        if (play_again.lower()=="no"):
            break
        else:
            count+=1

    elif(user.lower()=="paper"and computer=="rock"):
        print("User won! The computer chose rock")
        score+=1
        #asking if user wants to play again?
        play_again= input("Wanna play again?? : ")
        if (play_again.lower()=="no"):
            break
        else:
            count+=1

    elif(user.lower()=="scissor"and computer=="paper"):
        print("User won! The computer chose paper")
        score+=1
        #asking if user wants to play again?
        play_again= input("Wanna play again??: ")
        if (play_again.lower()=="no"):
            break
        else:
            count+=1

    else:
        print("Oh no! Computer won!")
        #asking if user wants to play again?
        play_again= input("Wanna play again?? : ")
        if (play_again.lower()=="no"):
            break
        else:
            count+=1

#final scores and plays:
print()
print(f"Number of plays: {count}")
print()
print(f"Number of ties' : {tie}")
print()
print(f"Total score: {score} !")
print()
print("THANKS FOR PLAYING!!")

