# Number Guessing Game & Word Counter

## Project Description
This project is a Python-based application that combines a Number Guessing Game and a Word Counter.

The Number Guessing Game allows users to guess a randomly generated number between 1 and 100 within a limited number of attempts. The Word Counter reads a text file and displays the total number of words, unique words, and the most frequently used words.

## Features
- Random number generation using Python's `random` module.
- Limited attempts to guess the correct number.
- Score calculation based on incorrect guesses.
- Best score tracking.
- Option to replay the game.
- Reads text files and counts words.
- Displays total words and unique words.
- Shows the top 10 most frequently used words.
- Handles invalid input and missing files.

## Technologies Used
- Python
- Random Module
- String Module
- Collections Module
- File Handling

## How to Run
1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Make sure `main.py` and `sample.txt` are in the same folder.
4. Open the terminal.
5. Run the following command:

```bash
python main.py
```

## Scoring System
- Starting score: 100 points.
- Each incorrect guess reduces the score by 10 points.
- The best score is tracked during the session.

## Project Structure

```text
Number-Guessing-Game-Word-Counter/
│
├── main.py
├── sample.txt
└── README.md
```

