# Imports
import random
import ascii_interface


# Words to be chosen from randomly by the program
words = ['volcano', 'azure', 'procedural', 'island', 'combatant', 'soccer']

hangman_word = random.choice(words)
print(f"Welcome to the Hangman Game! Guess the word: {"_" * len(hangman_word)}")

# Set 'guessed_word' variable
guessed_word = ""

# Set list of the used letters
used_letters = []

# Current lives
no_of_lives = 6

while guessed_word != hangman_word:
    user_choice = input("Type your choice: ")

    if user_choice in used_letters:
        print("You already guessed this letter! Retry!")
    else:
        used_letters.append(user_choice)

        if user_choice not in hangman_word:
            no_of_lives -= 1
            if no_of_lives == 0:
                print(ascii_interface.hangman_stages[6])
                print(f"You LOST! The word was: *{hangman_word}*")
                break
            else:
                print(ascii_interface.hangman_stages[6-no_of_lives])
                print(f"Wrong letter! *{user_choice}* is not in the word!"
                      f" {ascii_interface.lives.replace('no_of_lives', str(no_of_lives))}")
                print("Guess the word: " + guessed_word)
        else:
            guessed_word = ""
            for letter in hangman_word:
                if letter in used_letters:
                    guessed_word += letter
                else:
                    guessed_word += "_"
            print(f"You guessed this letter: *{user_choice}* !", )
            if guessed_word == hangman_word:
                print(f"You guessed the word {hangman_word}! Congratulations!")
            else:
                print(f"Guess the word: {guessed_word}!")