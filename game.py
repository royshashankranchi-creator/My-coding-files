def guess_num() :
    num = 34
    max_attempts =  5
    attempts = 0

    while attempts < max_attempts :
        guess = int(input("Attempts { attempts + 1} / {max_attempts} - enter the num(1-100): "))
        if guess == num :
            print("yay ! you have guessed it right ")
        elif guess > num : 
            print("your guess high than the num , try again !") 
        else :
            print("your guess is low than the num , try again !")  
        attempts += 1
        
    input(f"Sorry, you're out of guesses. The correct number was {num}. You lose 😢")       
    
guess_num()                   
                 