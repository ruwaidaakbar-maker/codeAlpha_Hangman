import random
words = ["python", "computer", "program", "keyboard", "internet"]

word = random.choice(words)

guessed_letters = []
incorrect_guesses = 6
print("===== HANGMAN GAME =====")
print("Guess the word one letter at a time!")
print("You have 6 incorrect guesses.")

while incorrect_guesses > 0:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Guessed letters:", guessed_letters)
    print("Incorrect guesses left:", incorrect_guesses)

    if "_" not in display_word:
        print("You Win!")
        print("The word was:", word)
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        incorrect_guesses -= 1
        print("Wrong guess!")

else:
    print("Game Over!")
    print("The correct word was:", word)
  
