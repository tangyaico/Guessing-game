#Write my first piece of code - hellow world

#print ("hello world")



# The number‑guessing game is a classic next step after “Hello World” because it’s small, 
# but it introduces several core programming ideas. The basic concept is: the program picks 
# (or “thinks of”) a secret number within a certain range, and the player tries to guess it within a limited number of attempts. 
#  After each guess, the program gives feedback like “Too high” or “Too low” until the player wins or runs out of tries.

# Key requirements you could include:

# Define a range for the secret number (e.g., 1 to 10).
# Use the computer to select a random number in that range.
# Ask the user for input each turn (their guess).
# Compare the guess with the secret number.
# Give feedback (“too high/too low” or “correct”).
# Limit the number of attempts.
# End the game with either a win message or reveal the correct answer if the player fails.
# You can also set optional “stretch” requirements, like keeping score, letting the player choose the range, or looping so the game can be played multiple times.
# """



####guessing game######

# import random
# secretnumber = random.randint(1, 20)

# print (secretnumber)


# Ask user to give nunber 1-20

# If number = random number then correct
# else print too high or too low

# If number is greater than random then too high
# else too low

# Limit the number of attempts.
# End the game with either a win message or reveal the correct answer if the player fails.




print("************************************************************")
print("****************Welcome to the guessing game****************")
print("************************************************************\n")
import random
secretnumber = random.randint(1, 20)
print("Hello Zachary Lincoln Tang, fresh kicks you got there!\n")


for i in range(1, 4):
    
    while True:
        z = input("Give me a number to guess the number between 1 to 20?\n") # User types text Examples# abc# 12.5# empty input# spaces
        if not z.isdigit():
            print("Invalid input")
            continue

        playernumber = int(z)
        if playernumber < 1 or playernumber > 20:
            print("Invalid number, please choose a number between 1 and 20") # User types a number outside the range Examples# 0# 21# -5# 999
            continue
        break
 
    if secretnumber == playernumber:
        print("secret " + str(secretnumber))
        print("You WIN")
        exit()
    else:
        if playernumber > secretnumber:
            print("\nYou number is too high")
        else:
            print("Your number is too low")
    print("Try Again\n")

print("You have max 3 attempts")
print("secret " + str(secretnumber))
print("YOU LOSE")

# End of guessing game######    