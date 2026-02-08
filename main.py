import random

number = random.randint(1, 100)
attempts = 6

while attempts > 0:
    guess = int(input('Guess a number between 1 and 100: '))

    if guess > number:
        print('Number guessed is high')
    elif guess < number:
        print('Number guessed is low')
    else:
        print(f'You guessed the right number: {number}')
        break

    attempts -= 1

    if attempts == 0:
        print(f'You have no more attempts left. The number was {number}')
   