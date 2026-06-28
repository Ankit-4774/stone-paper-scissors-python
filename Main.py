# stone, paper scissors game
import random
'''
1 is stone 
2 is paper 
3 is scissor
'''
computer_choice = random.choice([1, 2, 3])
you_choice = input("Enter your choice : ").lower().strip()

choice_dict = {"stone": 1, "paper": 2, "scissor": 3}
reverse_choice_dict = {1: "stone", 2: "paper", 3: "scissor"}
if you_choice in choice_dict:
    you_choice = choice_dict[you_choice]
if you_choice not in choice_dict.values():
    print("Invalid input")
    exit()

print (f"Computer choice is : {reverse_choice_dict[computer_choice]}")
print (f"Your choice is : {reverse_choice_dict[you_choice]}")


if you_choice == computer_choice:
    print("Draw")
else:
    if (you_choice == 1 and computer_choice == 3) or (you_choice == 2 and computer_choice == 1) or (you_choice == 3 and computer_choice == 2):
        print("You win")
    elif (you_choice == 1 and computer_choice == 2) or (you_choice == 2 and computer_choice == 3) or (you_choice == 3 and computer_choice == 1):
        print("you lose")
    else:
        print("Invalid input")


