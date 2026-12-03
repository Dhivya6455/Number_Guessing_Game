
# PROJECT 02: Number Guessing Game & Word Counter

import random
import string
from collections import Counter


# Function to play Number Guessing Game
def play_game(best_score):
    while True:
        secret_number = random.randint(1, 100)
        attempts = 0
        score = 100
        max_attempts = 10
        won = False

        print("\n===== NUMBER GUESSING GAME =====")
        print("Guess a number between 1 and 100")
        print("You have 10 attempts.")
        print("Each wrong guess reduces 10 points.")

        while attempts < max_attempts:
            try:
                guess = int(input("\nEnter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue

                attempts += 1

                if guess == secret_number:
                    print("Congratulations! Correct guess!")
                    won = True
                    break

                elif guess < secret_number:
                    print("Too low! Try again.")

                else:
                    print("Too high! Try again.")

                score -= 10
                print("Attempts used:", attempts)

            except ValueError:
                print("Invalid input! Enter a whole number.")

        if won:
            print("\nYour score:", score)
            print("Attempts used:", attempts)

            if score > best_score:
                best_score = score
                print("New best score!")

        else:
            score = 0
            print("\nGame over!")
            print("The secret number was:", secret_number)
            print("Your score: 0")

        print("Best score:", best_score)

        again = input("\nDo you want to play again? (yes/no): ").lower()

        if again != "yes":
            break

    return best_score


# Function to count words in a text file
def count_words(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("File not found:", path)
        return None

    # Remove punctuation
    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    # Split text into words
    words = text.split()

    # Count word frequency
    word_counts = Counter(words)

    return word_counts


# Function to display word count
def word_counter():
    print("\n===== WORD COUNTER =====")

    filename = input("Enter text file name (default: sample.txt): ").strip()

    if not filename:
        filename = "sample.txt"

    counts = count_words(filename)

    if counts is None:
        return

    print("\n===== WORD COUNT RESULTS =====")

    print("Total words:", sum(counts.values()))
    print("Unique words:", len(counts))

    if not counts:
        print("The file is empty or contains no words.")
        return

    print("\nTop 10 Most Common Words")
    print("------------------------------")
    print(f"{'Word':<15}{'Count':>5}")
    print("------------------------------")

    for word, number in counts.most_common(10):
        print(f"{word:<15}{number:>5}")


# Main menu
def main():
    best_score = 0

    while True:
        print("\n===== MAIN MENU =====")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a File")
        print("3. Quit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            best_score = play_game(best_score)

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")


# Start the program
if __name__ == "__main__":
    main()
