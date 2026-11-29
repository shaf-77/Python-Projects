import random

top_of_range=input("Type a number: ")

if top_of_range.isdigit():
    top_of_range=int(top_of_range) 
    if top_of_range <= 0:
        print("Please type a number larger than 0.")
        quit()
else:
    print("Please enter a number!!!")
    quit()

#here the upper bound says that the random number should be within the top_of_range, the user specified
random_number=random.randint(0, top_of_range) #randint() includes both lower and upper bounds
guesses=0

while True:
    guesses += 1  #increment the guesses every time the user makes a guess so as to get the total number of guesses the user had to have to finally get the correct number
    user_guess=input("Make a guess: ")
    if user_guess.isdigit():
        user_guess=int(user_guess)
    else:
        print("Please type a number!!!")
        continue

    if user_guess == random_number:
        print("You got it!!!")
        break  #End the loop as we finally got the answer
    elif user_guess > random_number:
        print("You are above the number.")
    else:
        print("You are below the number.")


print("You got it in",guesses,"guesses")
#the above line is similar to - print("You got it in " +str(guesses)+ " guesses")