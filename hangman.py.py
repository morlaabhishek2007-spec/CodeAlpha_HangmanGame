import random

words = ["apple", "mango", "tiger", "chair", "robot"]

chosen_word = random.choice(words)

display = ["_"] * len(chosen_word)

lives = 6

guessed_letters = []

print("=== HANGMAN GAME ===")

while lives > 0 and "_" in display:

    print("\nWord:", " ".join(display))
    print("Lives:", lives)
    print("Guessed Letters:", guessed_letters)

    guess = input("Enter a letter: ").lower()

    # Validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet.")
        continue

    # Already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Correct guess
    if guess in chosen_word:

        for i in range(len(chosen_word)):
            if chosen_word[i] == guess:
                display[i] = guess

        print("Correct!")

    else:
        lives -= 1
        print("Wrong!")

# Final Result
if "_" not in display:
    print("\nCongratulations! You Won!")
else:
    print("\nGame Over!")
    print("The word was:", chosen_word)