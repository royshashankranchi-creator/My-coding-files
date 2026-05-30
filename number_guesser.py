import random
top_of_the_range = input("type  the number")

if top_of_the_range.isdigit():
    top_of_the_range = int(top_of_the_range)
    if top_of_the_range <= 0:
        print("type a no larger than 0")
        quit()
else:
    print("type a number")

random_number = random.randint(0,top_of_the_range)
guesses = 0

while True:
    guesses += 1
    user_guess = input("make a guess")
    if user_guess.isdigit():
        user_guess = int(user_guess)
    else:
        print("type a no.")
    if user_guess == random_number:
        print("u got it!")
        break
    elif user_guess > random_number:
        print("type a smaller no")
    else:
        print("type a bigger no")

print(" you got it in ", guesses ,"guesses")
        
           
    




