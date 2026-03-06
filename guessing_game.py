import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)
# Initialize the guess variable to 0
guess = 0
# Initialize the play count variable to 0
play_count = 0
# Set the play limit to 3
play_limit = 10
# Initialize the out of guesses variable to False
out_of_guesses = False

# while loop to keep asking for guesses until the correct number is guessed or the user runs out of guesses
while guess != secret_number and not out_of_guesses:
    # if the user has not reached the play limit
    if play_count < play_limit:
        # ask the user to guess the number and return an error message if input is incorrect
        try:
            guess = int(input("Guess the number between 1 and 100: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue
        # increment the play count
        play_count += 1
    # if the user has reached the play limit
    else:
        # set out_of_guesses to True
        out_of_guesses = True
        # print a message to the user that they have run out of guesses and they lose
        print("You have run out of guesses, YOU lOSE😩")
        # break out of the loop
        break

    if guess == secret_number:
        print('Congratulations! You guessed the number!🥳')
    elif play_count == (play_limit-1):
        if guess < secret_number:
            print('Too low, last chance!!')
        else:
            print('Too high, last chance!!')
    elif play_count == play_limit:
        if guess < secret_number:
            print('Too low, game over😭')
        else:
            print('Too high, game over😭')
    elif guess < secret_number:
        print('Too low! Try again.')
    elif guess > secret_number:
        print('Too high! Try again.')
