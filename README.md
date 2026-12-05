# 🎮 Hangman Game

A terminal-based Hangman game written in Python. The computer picks a secret word, and you try to guess it one letter at a time before you run out of wrong guesses.

This is my first project from the CodeAlpha Python Programming Internship.

## Project Overview

The game chooses one word at random from a list of five. It shows the word as blanks, like `_ _ _ _ _ _`, and you type one letter per turn. A correct letter fills in every matching blank. A wrong letter uses up one of your 6 chances.

You win by revealing every letter before the chances run out. If you make 6 wrong guesses, the game ends and tells you the word.

Everything happens in the console. There are no graphics, sounds, files or internet connection involved.

## Features

- **Random word:** picks one word from a built-in list of five (`python`, `laptop`, `garden`, `planet`, `coffee`).
- **Hidden word display:** shows guessed letters in place and blanks for the rest.
- **6 wrong guesses allowed:** the game shows how many are left after every turn.
- **Guessed letters list:** shows every letter you have tried so far, in the order you tried them.
- **Case-insensitive input:** `A` and `a` are treated the same, and extra spaces are ignored.
- **Input checking:** anything that is not a single letter is rejected with a message.
- **Repeat detection:** guessing the same letter twice shows a message instead of costing you a life.
- **Win and lose messages:** the secret word is revealed at the end either way.

## Technologies Used

| Type | Name |
|------|------|
| Language | Python 3 |
| Built-in module | `random` (part of Python's standard library) |
| External libraries | None |

You do not need to install anything with `pip`.

## How the Game Works

1. The game prints a welcome message and picks a random word.
2. It shows the word as blanks, along with the wrong guesses left (starting at 6) and the letters guessed so far.
3. You type one letter and press Enter.
4. If the input is not a single letter, or you already tried that letter, the game tells you and asks again. No life is lost.
5. If the letter is in the word, the matching blanks are filled in.
6. If the letter is not in the word, you lose one chance.
7. Steps 2 to 6 repeat until you reveal the whole word (you win) or use all 6 wrong guesses (you lose).

## Project Structure

```text
.
├── hangman.py
└── README.md
```

- `hangman.py` contains the whole game.

## Requirements

- Python 3

No other packages are needed.

## Installation and Setup

**1. Get the project files**

Clone the repository:

```bash
git clone https://github.com/MRohaabBaig/Hangman-Game.git
```

Or download it as a ZIP from the green **Code** button on GitHub and unzip it.

**2. Open the project folder**

```bash
cd Hangman-Game
```

**3. Check that Python is installed**

```bash
python --version
```

You should see a Python 3 version number. On macOS or Linux, you may need to use `python3 --version` instead.

## How to Run

```bash
python hangman.py
```

On macOS or Linux, if `python` does not work, use:

```bash
python3 hangman.py
```

## Example Gameplay

The word is picked at random, so your game will look different. This example is illustrative, with `coffee` as the secret word. The output format matches the game's real messages.

```text
Welcome to Hangman! Guess the word one letter at a time.

Word: _ _ _ _ _ _ 
Wrong guesses left: 6
Guessed so far: 
Your guess: e
Good guess!

Word: _ _ _ _ e e 
Wrong guesses left: 6
Guessed so far: e
Your guess: a
Nope, that letter isn't in the word.

Word: _ _ _ _ e e 
Wrong guesses left: 5
Guessed so far: e a
Your guess: e
You already tried that one.

Word: _ _ _ _ e e 
Wrong guesses left: 5
Guessed so far: e a
Your guess: 7
Type a single letter.

Word: _ _ _ _ e e 
Wrong guesses left: 5
Guessed so far: e a
Your guess: f
Good guess!

Word: _ _ f f e e 
Wrong guesses left: 5
Guessed so far: e a f
Your guess: c
Good guess!

Word: c _ f f e e 
Wrong guesses left: 5
Guessed so far: e a f c
Your guess: o
Good guess!

Word: c o f f e e 
Wrong guesses left: 5
Guessed so far: e a f c o

You got it! The word was coffee
```

## Concepts Practiced

- **Variables:** storing the chosen word, the wrong-guess count, the limit of 6, and a `won` flag.
- **Lists:** one list holds the five words, another keeps track of the letters guessed.
- **`random` module:** `random.choice()` picks the secret word.
- **`while` loop:** keeps the game running until the player wins or runs out of guesses.
- **`for` loop:** goes through the word letter by letter to build the display.
- **Conditional statements:** `if`, `elif` and `else` handle bad input, repeated letters, and right or wrong guesses.
- **User input:** `input()` reads each guess from the keyboard.
- **Input validation:** `len()` and `isalpha()` make sure the guess is exactly one letter.
- **String operations:** `.lower()`, `.strip()`, `in`, string joining and building a string piece by piece.
- **`break`:** stops the loop as soon as the word is fully revealed.

## Learning Outcomes

Building this game helped me practice:

- Planning a program as a loop that repeats until a condition is met.
- Checking user input before using it, so typos and repeats don't break the game.
- Working with lists and strings together.
- Splitting a problem into small steps: show the word, read a guess, check it, update the state.

## Internship Information

This project was built as part of the **CodeAlpha Python Programming Internship**. It is my first project in the program.

## Author

**Muhammad Ruhaab Baig**
GitHub: [MRohaabBaig](https://github.com/MRohaabBaig)
