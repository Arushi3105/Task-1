import random

# List of 5 predefined words
words = ["python", "apple", "banana", "computer", "flower"]

while True:
    # Select a random word
    word = random.choice(words)

    guessed_letters = []
    incorrect_guesses = 0
    max_guesses = 6

    print("\n===== Welcome to Hangman =====")

    while incorrect_guesses < max_guesses:
        display = ""

        # Display guessed letters and underscores
        for letter in word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord:", display)

        # Check if player has guessed the word
        if "_" not in display:
            print("🎉 Congratulations! You guessed the word:", word)
            break

        guess = input("Enter a letter: ").lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet.")
            continue

        # Check if already guessed
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        # Check correct or incorrect guess
        if guess in word:
            print("Correct!")
        else:
            incorrect_guesses += 1
            print("Wrong!")
            print("Remaining chances:", max_guesses - incorrect_guesses)

    # Game Over
    if incorrect_guesses == max_guesses:
        print("\n💀 Game Over!")
        print("The correct word was:", word)

    # Restart option
    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing! 👋")
        break