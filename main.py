# 1 for snake paper
# -1 for water  stone
# 0 for gun  scissor
import random
import time
your_score = 0
comp_score = 0
draws = 0
while True:
    print("Enter 's' for Snake ")
    print("Enter 'w' for Water ")
    print("Enter 'g' for Gun ")
    computer = random.choice([-1,0,1])

    youstr = input("Enter your choice: ")

    dict = {"s": 1, "w": -1, "g": 0}
    reverseDict = {1 : "snake", -1 :"Water", 0 : "gun"}



    if youstr not in ["s" , "w", "g"]:
        print("Invalid choice, Try again.")
        continue

    you = dict[youstr]
    print(f"your choice is {reverseDict[you]}")
    print("Computer is Thinking.................")
    time.sleep(2)
    print("computer is calculating.................")
    time.sleep(2)
    
    print(f"Computer chose {reverseDict[computer]}")

    if(computer == you):
        print("it's Draw ")
        draws += 1

    # 1 for snake paper =====-1 for water stone==== 0 for gun scissor


    else:
        if(computer == -1 and you == 1):
            print("You Won")
            your_score+= 1
        elif(computer == -1 and you == 0):
            print("You Lose")
            comp_score += 1

        elif(computer == 1 and you == 0):
            print("You Won ")
            your_score += 1
        elif(computer == 1 and you == -1):
            print("You Lose ")
            comp_score += 1
        elif(computer == 0 and you == -1):
            print("You Won")
            your_score += 1
        elif(computer == 0 and you == 1):
            print("You Lose ")
            comp_score += 1

    print(f"Your score = {your_score}")
    print(f"computer's  score = {comp_score}")
    print(f"draws = {draws}")
            
        
    choice = input("Do you want to play again?(y/n):").lower()
    if(choice == "n"):
        print("Thanks for Playing.")
        break