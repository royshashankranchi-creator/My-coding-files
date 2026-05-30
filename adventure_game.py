
name = input("Enter your name ? ")
print("Welcome to the adventure !!",name,".")

q1 = input("There is a long path ahead . You have two option either go on a horse or walk . Type(horse/walk)").lower()
if q1 == "horse":
    q2 = input("You took a fast start but suddenly some armed mens cover you . What will you do ? Type(run/fight)").lower()
    if q2 == "run":
        q3 = input(" They kill your horse and are behind you . You hide in a cave and  encounter a bear . What will you do ? Type(fight/run)").lower()
        if q3 == "fight" :
            print("you died")
        elif q3 == "run":
            print("you ran away but got caught by the guards")
        else:
            print("Invalid answer ! U lost")
elif q1 == "walk":
    q2 = input("You encounter an old man . He gives you a potion to drink . What will you do ? Type(drink/ignore)").lower()
    if q2 == "drink":
        print("you gain a hp boost !! And went ahead")
        q3 = input("You find an injured mercenary . You help them recover . They want to include you . Waht will u do? type (join/go away)").lower()
        if q3 == "join":
            print("You joined a mercenary and got a sword")
        elif q3 == "go away":
            print("You were killed")
        else:
            print("Invalid answer ! U lost")

else :
    print("Invalid answer ! U lost")
