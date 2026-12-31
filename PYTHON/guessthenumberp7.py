import random
EASY_ATTEMPTS = 10
HARD_ATTEMPTS = 5
def set_difficulty(level_chosen):
    """Sets the number of attempts based on the difficulty level chosen."""
    if level_chosen == "easy":
        return EASY_ATTEMPTS
    else:
        return HARD_ATTEMPTS
def check_answer(guess, answer, attempts):
    """Checks the user's guess against the actual answer and provides feedback."""
    if guess > answer:
        print("Too high.")
        return attempts - 1
    elif guess < answer:
        print("Too low.")
        return attempts - 1
    else:
        print(f"You got it! The answer was {answer}.")
def game():        
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    answer = random.randint(1, 100)
    print(f"Pssst, the correct answer is {answer}")  # For testing purposes
    level = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    attempts = set_difficulty(level)
    guess = 0
    while guess != answer:
        print(f"You have {attempts} attempts remaining to guess the number.")
        guess = int(input("Make a guess: "))
        attempts = check_answer(guess, answer, attempts)
        if attempts == 0:
            print("You've run out of guesses, you lose.")
            return  
        elif guess != answer:
            print("Guess again.")
game()
            