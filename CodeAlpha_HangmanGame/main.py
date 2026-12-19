import random

words = ["python", "computer", "developer", "college", "programming"]
secret_word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

print("===== WELCOME TO HANGMAN =====")

while wrong_guesses < max_wrong_guesses:
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Wrong guesses left:", max_wrong_guesses - wrong_guesses)
    print("Guessed letters:", guessed_letters)

    if all(letter in guessed_letters for letter in secret_word):
        break

    guess = input("Guess one letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter exactly one alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Sorry, that letter is not in the word.")

if all(letter in guessed_letters for letter in secret_word):
    print("\nCongratulations! You guessed the word:", secret_word)
else:
    print("\nGame over! The word was:", secret_word)
