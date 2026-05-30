import random
user_win = 0
computer_win = 0
options = ["rock","paper","scissor"]

while True :
    user_input = input(" type rock / paper  /scissor / q for quit  ").lower()
    if user_input == "q":
        break
    if user_input not in options:
        continue
    random_number = random.randint(0,2)
    computer_pick = options[random_number]
    print("computer picks",computer_pick + ".")
    
    if user_input == "rock" and computer_pick == "scissor":
        print("user wins!")
        user_win += 1
    elif user_input == "scissor" and computer_pick == "paper":
        print("user wins!")
        user_win += 1
    elif user_input == "paper" and computer_pick == "rock":
        print("user wins!")
        user_win += 1
    else :
        print("computer wins!")
        computer_win += 1

print("user wins",user_win,"times")
print("computer wins",computer_win,"times")
print("goodbye!!")