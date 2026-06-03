import random

# 1. Predefined list of 5 words
word_list = ["python", "internship", "coding", "software", "student"]

# Randomly choose one word from the list
secret_word = random.choice(word_list)

# Keep track of correctly guessed letters
guessed_letters = []

# Limit incorrect guesses to 6
attempts_left = 6

print("Welcome to Hangman!")
print(f"The word has {len(secret_word)} letters.")

# 2. The Main Game Loop
while attempts_left > 0:
    # Display the current state of the word (e.g., _ _ t h _ n)
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
            
    print("\nWord: " + display_word.strip())
    print(f"Attempts left: {attempts_left}")
    
    # Check if the player has revealed all the letters
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word correctly!")
        break

    # Get player input
    guess = input("Guess a letter: ").lower()

    # Basic input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid letter.")
        continue
        
    if guess in guessed_letters:
        print("You already guessed that letter! Try another one.")
        continue

    # Add the guess to our list of tracked letters
    guessed_letters.append(guess)

    # Check if the guess is right or wrong
    if guess in secret_word:
        print(f"Good job! '{guess}' is in the word.")
    else:
        print(f"Sorry, '{guess}' is not in the word.")
        attempts_left -= 1

# 3. Game Over Condition
if attempts_left == 0:
    print(f"\nGame Over! You ran out of attempts. The word was: '{secret_word}'")