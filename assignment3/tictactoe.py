# === TASK 1: Create custom exception class ===
class TictactoeException(Exception):
    """
    Custom exception for Tic-Tac-Toe game errors.
    Inherits from the built-in Exception class.
    """
    
    def __init__(self, message):
        """
        Initialize the exception with a custom message.
        
        Args:
            message: The error message to display
        """
        self.message = message
        # Call the parent class (Exception) __init__ method
        super().__init__(self.message)


# === TASK 2: Create Board class ===
class Board:
    """
    Represents a Tic-Tac-Toe game board.
    Manages game state, moves, and win conditions.
    """
    
    # Class variable: valid moves that players can make
    valid_moves = [
        "upper left", "upper center", "upper right",
        "middle left", "center", "middle right",
        "lower left", "lower center", "lower right"
    ]
    
    def __init__(self):
        """
        Initialize a new Tic-Tac-Toe board.
        Creates a 3x3 grid filled with spaces and sets X to go first.
        """
        # Create a 3x3 board filled with spaces
        self.board_array = [
            [" ", " ", " "],
            [" ", " ", " "],
            [" ", " ", " "]
        ]
        # X always goes first
        self.turn = "X"
    
    def __str__(self):
        """
        Convert the board to a displayable string.
        
        Returns:
            A formatted string showing the current board state
        """
        lines = []
        lines.append(f" {self.board_array[0][0]} | "
                     f"{self.board_array[0][1]} | "
                     f"{self.board_array[0][2]} \n")
        lines.append("-----------\n")
        lines.append(f" {self.board_array[1][0]} | "
                     f"{self.board_array[1][1]} | "
                     f"{self.board_array[1][2]} \n")
        lines.append("-----------\n")
        lines.append(f" {self.board_array[2][0]} | "
                     f"{self.board_array[2][1]} | "
                     f"{self.board_array[2][2]} \n")
        return "".join(lines)
    
    def move(self, move_string):
        """
        Make a move on the board.
        
        Args:
            move_string: A string representing the move location
            
        Raises:
            TictactoeException: If the move is invalid or spot is taken
        """
        # Check if the move is valid
        if move_string not in Board.valid_moves:
            raise TictactoeException("That's not a valid move.")
        
        # Convert move string to array indices
        move_index = Board.valid_moves.index(move_string)
        row = move_index // 3  # Integer division for row
        column = move_index % 3  # Modulo for column
        
        # Check if the spot is already taken
        if self.board_array[row][column] != " ":
            raise TictactoeException("That spot is taken.")
        
        # Make the move
        self.board_array[row][column] = self.turn
        
        # Switch turns
        if self.turn == "X":
            self.turn = "O"
        else:
            self.turn = "X"
    
    def whats_next(self):
        """
        Check the game status: win, cat's game, or continue.
        
        Returns:
            A tuple (game_over, message) where:
            - game_over is True if the game is finished, False otherwise
            - message describes the game state
        """
        # Check for cat's game (board full with no winner)
        cat = True
        for i in range(3):
            for j in range(3):
                if self.board_array[i][j] == " ":
                    cat = False
                else:
                    continue
                break
            else:
                continue
            break
        
        if cat:
            return (True, "Cat's Game.")
        
        # Check for a win
        win = False
        
        # Check rows
        for i in range(3):
            if self.board_array[i][0] != " ":
                if (self.board_array[i][0] == self.board_array[i][1] and
                        self.board_array[i][1] == self.board_array[i][2]):
                    win = True
                    break
        
        # Check columns
        if not win:
            for i in range(3):
                if self.board_array[0][i] != " ":
                    if (self.board_array[0][i] == self.board_array[1][i] and
                            self.board_array[1][i] == self.board_array[2][i]):
                        win = True
                        break
        
        # Check diagonals
        if not win:
            if self.board_array[1][1] != " ":
                # Top-left to bottom-right diagonal
                if (self.board_array[0][0] == self.board_array[1][1] and
                        self.board_array[2][2] == self.board_array[1][1]):
                    win = True
                # Top-right to bottom-left diagonal
                if (self.board_array[0][2] == self.board_array[1][1] and
                        self.board_array[2][0] == self.board_array[1][1]):
                    win = True
        
        # Return the appropriate status
        if not win:
            if self.turn == "X":
                return (False, "X's turn.")
            else:
                return (False, "O's turn.")
        else:
            # If there's a win, the winner is the opposite of current turn
            if self.turn == "O":
                return (True, "X wins!")
            else:
                return (True, "O wins!")


# === TASK 3: Implement the game in mainline code ===
def play_tictactoe():
    """Play a complete game of Tic-Tac-Toe."""
    print("=" * 50)
    print("WELCOME TO TIC-TAC-TOE!")
    print("=" * 50)
    print("\nValid moves:")
    print("  upper left    | upper center  | upper right")
    print("  middle left   | center        | middle right")
    print("  lower left    | lower center  | lower right")
    print("\n" + "=" * 50 + "\n")
    
    # Create a new board
    board = Board()
    
    # Game loop
    while True:
        # Display the current board
        print("Current board:")
        print(board)
        
        # Check game status
        game_over, status_message = board.whats_next()
        
        if game_over:
            # Game is finished
            print("=" * 50)
            print(f"GAME OVER: {status_message}")
            print("=" * 50)
            break
        else:
            # Game continues - prompt for move
            print(status_message)
            move = input("Enter your move: ").strip().lower()
            
            # Try to make the move
            try:
                board.move(move)
                print()  # Blank line for readability
            except TictactoeException as e:
                # Handle invalid move or taken spot
                print(f"ERROR: {e.message}")
                print("Please try again.\n")


# === MAINLINE: Run the game ===
if __name__ == "__main__":
    while True:
        play_tictactoe()
        
        # Ask if they want to play again
        play_again = input("\nPlay again? (y/n): ").strip().lower()
        if play_again != 'y':
            print("\nThanks for playing! Goodbye!")
            break
        print("\n" + "=" * 50 + "\n")

