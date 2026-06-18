import random

choiceDict = {
    "Rock" : 0, 
    "Paper" : 1,
    "Scissor" : 2
}

reverseDict = {
    0 : "Rock",
    1 : "Paper",
    2 : "Scissor"
}

user_score = 0
comp_score = 0

while True:
    choice = input("Enter your choice (Rock, Paper, Scissor) or 'q' to quit: ")

    if choice == "q":
        print("Thanks for playing!")
        break

    if choice not in choiceDict:
        print("Invalid choice! Please choose Rock, Paper, or Scissor.")
        continue

    comp = random.randint(0, 2)
    you = choiceDict[choice]

    
    print(f"You chose {reverseDict[you]}\nComputer Chose {reverseDict[comp]}")

    if(comp == you):
        print("Draw")
    elif(comp == 2 and you == 1) or (comp == 1 and you == 0) or (comp == 0 and you == 2):
        print("You lose")
        comp_score += 1
    else:
        print("You win")
        user_score += 1
    print(f"Your score = {user_score}\n Computer score = {comp_score}")