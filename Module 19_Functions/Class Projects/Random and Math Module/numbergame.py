import random
playing = True

number = random.randint(1, 10)

print("I will generate number between 1 and 10. You have to guess it.")

while playing:
    guess = int(input("Enter your guess: "))

    if guess == number:
        print("Congratulations! You guessed the number.")
        print("The number was:", number )   
        playing = False
        break
    else:
        print("The number was:", number)
        print("Wrong guess. Try again.")
