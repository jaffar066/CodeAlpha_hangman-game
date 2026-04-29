import random
from words import word_list

word = random.choice(word_list)
guessed_letters = []
lives = 6

print("🎮 Welcome to Hangman!")

while lives > 0:
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display.strip())
    print("Guessed:", guessed_letters)

    if "_" not in display:
        print("🎉 You Win! The word was:", word)
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Enter one letter only")
        continue

    if guess in guessed_letters:
        print("⚠ Already guessed")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        lives -= 1
        print("❌ Wrong guess!")

if lives == 0:
    print("💀 Game Over! The word was:", word)