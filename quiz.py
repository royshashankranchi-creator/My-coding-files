import json
with open("question.json","r") as file :
    quiz_data = json.load(file)
print("Welcome to the game of Quiz !!")
name = input("Enter your name? ")
score = 0 
for item in quiz_data:
    print(item["question"])
    guess = input("Your answer : ").lower()
    if guess.strip() == item["answer"].lower():
        print("Correct!!")
        score += 1
    else:
        print(f"Wrong.The correct answer was {item["answer"]}\n")
print("Game over!")
print(" You got " + str(score) + " correct ")
print(" That is " + str((score/len(quiz_data))*100) + "%")
