import random
words_list = ["python", "java", "kotlin", "javascript", "hangman", "programming", "developer", "algorithm", "function", "variable"]
chosen_word = random.choice(words_list)
print(chosen_word)
print("Welcome to the Hangman Game!")
display=[]
for i in range(len(chosen_word)):
    display+="_"
print(display)
lives=6
game_over=False
while not game_over:
    guess=input("Guess a letter: ").lower()
    for position in range(len(chosen_word)):
        letter=chosen_word[position]
        if letter==guess:
            display[position]=letter
    print(" ".join(display))    
    if guess not in chosen_word:
        lives-=1
        print(f"You guessed {guess}, that's not in the word. You lose a life.")
        if lives==0:
            game_over=True
            print("You lose.")
    
    if "_" not in display:
        game_over=True
        print("You win.")
     

