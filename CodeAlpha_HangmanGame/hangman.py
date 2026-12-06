import random

def play_hangman():
    words = ["python", "developer", "internship", "algorithm", "variable"]
    secret_word = random.choice(words)
    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = 6

    print("Welcome to Hangman!")
    print(f"You have {max_attempts} incorrect guesses allowed.\n")

    while incorrect_guesses < max_attempts:
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word.strip())
        print(f"Guessed letters: {', '.join(guessed_letters)}")
        print(f"Remaining attempts: {max_attempts - incorrect_guesses}")

        if "_" not in display_word:
            print("\nCongratulations! You guessed the word:", secret_word)
            break

        guess = input("\nGuess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single alphabet letter.\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another one.\n")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Good guess!\n")
        else:
            incorrect_guesses += 1
            print(f"Wrong guess! '{guess}' is not in the word.\n")

    if incorrect_guesses == max_attempts:
        print("Game Over! You ran out of attempts.")
        print("The secret word was:", secret_word)

if __name__ == "__main__":
    play_hangman()