# CodeAlpha Task 1: Hangman Game
# Author: [Your Name]
# Internship: CodeAlpha Python Programming Internship

import random

# Step 1: Define a small list of predefined words
words = ["python", "developer", "hangman", "internship", "programming"]

# Step 2: Randomly choose one word
word_to_guess = random.choice(words)
word_display = ["_"] * len(word_to_guess)  # Underscores for hidden letters

# Step 3: Initialize game variables
attempts = 6
guessed_letters = []

print("🎯 Welcome to the Hangman Game!")
print("Try to guess the hidden word letter by letter.")
print("You have 6 incorrect attempts.\n")

# Step 4: Main game loop
while attempts > 0 and "_" in word_display:
    print("Word:", " ".join(word_display))
    print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")
    print(f"Remaining attempts: {attempts}")

    # Take input
    guess = input("\nEnter a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Please enter a single valid letter.\n")
        continue

    if guess in guessed_letters:
        print("⚠ You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    # Step 5: Check guess
    if guess in word_to_guess:
        print("✅ Good guess!\n")
        # Reveal the letter in word_display
        for i, letter in enumerate(word_to_guess):
            if letter == guess:
                word_display[i] = guess
    else:
        print("❌ Wrong guess!\n")
        attempts -= 1

# Step 6: Game result
if "_" not in word_display:
    print("🎉 Congratulations! You guessed the word:", word_to_guess.upper())
else:
    print("💀 Game Over! The word was:", word_to_guess.upper())
