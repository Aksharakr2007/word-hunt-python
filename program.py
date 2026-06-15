import random

def play_game():
    word_bank = ['python', 'developer', 'github', 'program', 'terminal', 'logistic']
    secret_word = random.choice(word_bank)
    guessed_letters = set()
    attempts = 6

    print("====================================")
    print("Welcome to the Letter Guessing Game!")
    print("====================================")
    print(f"The word has {len(secret_word)} letters.")

    while attempts > 0:
        display_word = [letter if letter in guessed_letters else '_' for letter in secret_word]
        print("\nCurrent word: " + " ".join(display_word))
        print(f"Attempts remaining: {attempts}")
        
        if '_' not in display_word:
            print(f"\nCongratulations! You guessed the word: {secret_word} 🎉")
            break

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter.")
            continue
        
        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.")
        else:
            print(f"Sorry, '{guess}' is not in the word.")
            attempts -= 1

    if attempts == 0:
        print(f"\nGame Over! The correct word was: {secret_word}")

if __name__ == "__main__":
    play_game()