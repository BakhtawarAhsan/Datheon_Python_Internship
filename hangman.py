import random

# ASCII gallows stages for 0 to 6 wrong attempts
stages = [
    """
       ------
       |    |
       |
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    --------
    """
]

# Word pool and game state variables
words = ["python", "computer", "programming", "developer"]
secret_word = random.choice(words)
guessed_letters = set()
attempts = 0

# Main game loop (maximum 6 wrong attempts allowed)
while attempts < 6:
    # Show current ASCII gallows, word progress, used letters, and remaining attempts
    print(stages[attempts])
    print("Word:", end=" ")

    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display += letter
        else:
            display += "_"
    print(display)

    print("Used letters:", ", ".join(sorted(guessed_letters)) if guessed_letters else "None")
    print("Attempts left:", 6 - attempts)

    # Take player's guess and normalize to lowercase
    guess = input("Enter a letter: ").lower()

    # Validate single alphabetic character input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid letter!")
        continue

    # Prevent duplicate guesses from costing an attempt
    if guess in guessed_letters:
        print("Already guessed!")
        continue

    # Record new guess and check against the secret word
    guessed_letters.add(guess)

    if guess in secret_word:
        print("Correct guess!")
    else:
        attempts += 1
        print("Wrong guess!")

    # Build updated word display after the guess
    updated_display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            updated_display += letter
        else:
            updated_display += "_"

    # Check win condition
    if "_" not in updated_display:
        print(stages[attempts])
        print("Word:", updated_display)
        print("Congratulations! You won!")
        break

# Show final gallows and secret word if all 6 attempts are used
if attempts == 6:
    print(stages[attempts])
    print("Game over! The word was:", secret_word)
