import random

words = ["python", "laptop", "garden", "planet", "coffee"]
word = random.choice(words)

guessed = []        # every letter the player has tried
wrong = 0
max_wrong = 6
won = False

print("Welcome to Hangman! Guess the word one letter at a time.")

while wrong < max_wrong:
    # Build the masked word, e.g. "p _ t _ o _"
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Wrong guesses left:", max_wrong - wrong)
    print("Guessed so far:", " ".join(guessed))

    if "_" not in display:
        won = True
        break

    guess = input("Your guess: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Type a single letter.")
    elif guess in guessed:
        print("You already tried that one.")
    else:
        guessed.append(guess)
        if guess in word:
            print("Good guess!")
        else:
            wrong += 1
            print("Nope, that letter isn't in the word.")

if won:
    print("\nYou got it! The word was", word)
else:
    print("\nOut of guesses. The word was", word)