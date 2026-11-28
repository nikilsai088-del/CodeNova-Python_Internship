# CodeNova Internship – Task 1: Number Guessing Game

## Project description

A command-line Python game in which the computer selects a random number and the player tries to guess it within a limited number of attempts.

## Features

* Three difficulty levels: Easy, Medium, and Hard
* Random number generation
* Higher/lower hints after each valid guess
* Input validation for menu choices and guesses
* Attempts counter
* Option to play again

## Difficulty levels

|Level|Number range|Attempts|
|-|-:|-:|
|Easy|1–10|5|
|Medium|1–50|7|
|Hard|1–100|10|

## Requirements

* Python 3
* No third-party libraries are required

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python number\_guessing\_game.py
```

On some systems, use:

```bash
python3 number\_guessing\_game.py
```

## How to play

1. Select a difficulty by entering 1, 2, or 3.
2. Enter a whole-number guess within the displayed range.
3. Read the hint: too low or too high.
4. Continue until you guess correctly or run out of attempts.
5. Choose whether to play another round.

## Input validation

* Invalid difficulty choices are rejected.
* Non-numeric guesses are rejected.
* Guesses outside the selected range are rejected.
* Invalid guesses do not use an attempt.

## Project structure

```text
CodeNova-Task-1/
├── number\_guessing\_game.py
└── README.md
```

## Internship task

CodeNova Virtual Internship Program – Python Programming, Month 1, Task 1: Number Guessing Game.

## Author

P.nikhil sai.

