import random

words = ["apple", "tiger", "house", "robot", "plant"]

word = random.choice(words)

display = ["_"] * len(word)

wrong_guesses = 0
max_wrong = 6

guessed_letters = []

while wrong_guesses < max_wrong and "_" in display:

    print("\nWord:", " ".join(display))
    print("Wrong guesses left:", max_wrong - wrong_guesses)

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        wrong_guesses += 1
        print("Wrong guess!")

if "_" not in display:
    print("\nCongratulations! You won!")
else:
    print("\nGame Over!")
    print("The word was:", word)