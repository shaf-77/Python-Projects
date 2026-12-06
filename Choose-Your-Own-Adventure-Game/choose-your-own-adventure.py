name=input("Type your name: ")
print("Welcome",name,"to this adventure!")

answer=input("You are on a dirt road, it has come to an end. Which way would you like to go, right or left? ").lower()
if answer == "left":
    answer=input("You come to a river. You can walk around it or swim across it. What would you choose (walk/swim)? ").lower()
    if answer == "walk":
        print("You walk for miles and run out of water. You LOSE!")
    elif answer == "swim":
        print("You swam across the river and were eaten by an alligator. You LOSE!")
    else:
        print("Not a valid option. You LOSE!")
elif answer == "right":
    answer=input("You come to a bridge and it looks wobbly. Do want to cross it or head back (cross/back)? ").lower()
    if answer == "cross":
        answer=input("You cross the bridge and meet a stranger. Do you talk to them (yes/no)? ").lower()
        if answer == "yes":
            print("You talk to the stranger and they offer you GOLD. You WIN!!!")
        elif answer == "no":
            print("You ignore the stranger and he gets offended. You LOSE!")
        else:
            print("Not a valid option. You LOSE!")
    elif answer == "back":
        print("You go back and LOSE!")
    else:
        print("Not a valid option. You LOSE!")
else:
    print("Not a valid option. You LOSE!")

print("Thank you for trying",name)