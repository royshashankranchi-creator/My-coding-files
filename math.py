from random import randrange as r
from time import time as t

questions = int(input("how many quesetions u want to answer "))
max_num = int(input("highest num u practiced"))
score = 0
start =t()
for q in range(questions):
    num1,num2= r(1,max_num + 1) , r(1,max_num + 1)
    answer = num1*num2
    u_ans = int(input(f'{num1} * {num2} = ?'))
    if u_ans == answer :
        score += 1
    end =t()
print(f'Thank you for playing! \nYou got {score} out of {questions} {round(score/questions *100)}%) correct in {round(end-start,1)}seconds ({round(end-start)/questions,1}')           


