#ROCK PAPER SCISSOR GAME
import random

me = 0
computer = 0

while True:

    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    choice = input("Enter your choice")

    options = ["Rock", "Paper", "Scissors"]
    comp = random.choice(options)

    if choice == "1":
        user = "Rock"
    elif choice == "2":
        user = "Paper"
    elif choice == "3":
        user = "Scissors"
    else:
        print("Wrong Input!")
        continue

    print("Your Choice :", user)
    print("Computer Choice :", comp)

    if user == comp:
        print("Match Draw!!!")

    elif (user == "Rock" and comp == "Scissors"):
         (user == "Paper" and comp == "Rock") 
         (user == "Scissors" and comp == "Paper")
         print("you Win!")
         me += 1

    else:
        print("Computer Wins!!!")
        computer += 1

    print("Score -> Me:", me, " Computer:", computer)

    again = input("play again (y/n): ")

    if again == "n":
        break

print("\n-------Game Over-------")
print("====== Final Score ======")
print("Me:", me)
print("Computer:", computer)