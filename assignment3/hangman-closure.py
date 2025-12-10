# === TASK 1: Declare make_hangman() function with closure ===
def make_hangman(secret_word):
    """
    Creates a hangman game closure for a given secret word.
    
    Args:
        secret_word: The word to be guessed
        
    Returns:
        hangman_closure: A function that processes guesses
    """
    # Array to store all guessed letters (persists across function calls)
    guesses = []
    
    def hangman_closure(letter):
        """
        Inner function (closure) that processes a single letter guess.
        
        Args:
            letter: A single letter guess
            
        Returns:
            True if all letters have been guessed, False otherwise
        """
        # Add the guessed letter to the guesses list
        guesses.append(letter.lower())
        
        # Build the display string with underscores for unguessed letters
        display = ""
        for char in secret_word.lower():
            if char in guesses:
                display += char
            else:
                display += "_"
        
        # Print the current state of the word
        print(f"Word: {display}")
        
        # Check if all letters have been guessed
        # Get unique letters in secret_word
        secret_letters = set(secret_word.lower())
        guessed_letters = set(guesses)
        
        # Return True if all secret letters have been guessed
        if secret_letters.issubset(guessed_letters):
            return True
        else:
            return False
    
    # Return the inner function (closure)
    return hangman_closure


# === TASK 2: Implement the hangman game ===
def play_hangman():
    """Play a complete hangman game using the closure."""
    print("=== Welcome to Hangman! ===\n")
    
    # Get the secret word from the user
    secret_word = input("Enter the secret word: ").strip()
    
    # Clear the screen (or at least add some blank lines)
    print("\n" * 50)  # Scroll the secret word off screen
    
    print("Let's play! Start guessing letters.")
    print("=" * 40)
    
    # Create the hangman closure with the secret word
    guess_letter = make_hangman(secret_word)
    
    # Keep track of all guesses for display
    all_guesses = []
    
    # Game loop: keep guessing until the word is complete
    while True:
        # Show previous guesses
        if all_guesses:
            print(f"Previous guesses: {', '.join(all_guesses)}")
        
        # Get a letter guess from the user
        letter = input("Guess a letter: ").strip()
        
        # Validate input
        if len(letter) != 1 or not letter.isalpha():
            print("Please enter a single letter!\n")
            continue
        
        # Add to all guesses for display
        all_guesses.append(letter.lower())
        
        # Process the guess using the closure
        all_guessed = guess_letter(letter)
        
        # Check if the game is won
        if all_guessed:
            print("\n" + "=" * 40)
            print("🎉 Congratulations! You guessed the word!")
            print(f"The word was: {secret_word}")
            print("=" * 40)
            break
        else:
            print()  # Blank line for readability


# === MAINLINE: Run the game ===
if __name__ == "__main__":
    while True:
        play_hangman()
        
        # Ask if they want to play again
        play_again = input("\nPlay again? (y/n): ").strip().lower()
        if play_again != 'y':
            print("\nThanks for playing! Goodbye!")
            break
        print("\n" + "=" * 40 + "\n")

