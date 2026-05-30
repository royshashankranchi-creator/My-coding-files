import random
#create a bag with 10 marbles
bag = ('green','green','green','green','green','black','red','red','red','white',)
#starting amount of money
start_purse = 1000
# current money amount
purse = start_purse
#result of last round
result = 0
#how many rounds
rounds = 3
#last marble
last_marble = 'none'
# welcome user to game
name = input("what is your name?")
print(f'welcome {name} to the game /n You start the game with {start_purse} gold pieces')
# loop drawing marbles
for draw in range (1,rounds + 1):
    #how much was bet
    bet = int(input( f"current purse : {purse} /n enter the amount you want to bet"))
    #draw marble
    marble = random.choice(bag)
    # win or loss
    if marble == 'green':
        result = bet
    elif marble == 'black':
        result = 10 * bet
    elif marble == 'white':
        result = -5 * bet        
    else :
        result = -bet    
    #calc win or loss/ result and new amount/purse
    purse += result
    #lose game if lose half of money
    if purse < 0.5 * start_purse :
        print(f'game over ! you lost too much gold')
        break
    #print results
    print(f'purse: {purse}, last result: ({marble}): {result}')
    print('')
# print final results
print('starting/ ending purse: ', start_purse, '/',purse)
print('gain/loss: ', ((purse-start_purse)/start_purse*100),'%')

