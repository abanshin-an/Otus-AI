"""
Tic Tac Toe Game
A simple command-line implementation of the classic Tic Tac Toe game.
"""


class TicTacToe:
    def __init__(self):
        """Initialize the game board and current player."""
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.game_over = False
        self.winner = None

    def print_board(self):
        """Display the current game board."""
        print("\n   |   |   ")
        print(f" {self.board[0][0]} | {self.board[0][1]} | {self.board[0][2]} ")
        print("___|___|___")
        print("   |   |   ")
        print(f" {self.board[1][0]} | {self.board[1][1]} | {self.board[1][2]} ")
        print("___|___|___")
        print("   |   |   ")
        print(f" {self.board[2][0]} | {self.board[2][1]} | {self.board[2][2]} ")
        print("   |   |   \n")

    def is_valid_move(self, row, col):
        """Check if the move is valid (within bounds and cell is empty)."""
        if row < 0 or row > 2 or col < 0 or col > 2:
            return False
        return self.board[row][col] == ' '

    def make_move(self, row, col):
        """Make a move on the board."""
        if self.is_valid_move(row, col):
            self.board[row][col] = self.current_player
            return True
        return False

    def check_winner(self):
        """Check if there's a winner."""
        # Check rows
        for row in self.board:
            if row[0] == row[1] == row[2] != ' ':
                return row[0]

        # Check columns
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] != ' ':
                return self.board[0][col]

        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != ' ':
            return self.board[0][0]
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != ' ':
            return self.board[0][2]

        return None

    def is_board_full(self):
        """Check if the board is full (tie game)."""
        for row in self.board:
            if ' ' in row:
                return False
        return True

    def switch_player(self):
        """Switch to the other player."""
        self.current_player = 'O' if self.current_player == 'X' else 'X'

    def get_move(self):
        """Get a valid move from the player."""
        while True:
            try:
                print(f"Player {self.current_player}'s turn")
                move = input("Enter your move (row col, e.g., '1 2'): ").strip().split()
                
                if len(move) != 2:
                    print("Invalid input! Please enter two numbers separated by a space.")
                    continue
                
                row, col = int(move[0]), int(move[1])
                
                # Convert to 0-indexed
                row -= 1
                col -= 1
                
                if self.is_valid_move(row, col):
                    return row, col
                else:
                    print("Invalid move! That cell is already taken or out of bounds.")
            except ValueError:
                print("Invalid input! Please enter numbers only.")
            except KeyboardInterrupt:
                print("\n\nGame interrupted. Goodbye!")
                exit(0)

    def play(self):
        """Main game loop."""
        print("=" * 40)
        print("Welcome to Tic Tac Toe!")
        print("=" * 40)
        print("\nInstructions:")
        print("- Enter moves as 'row col' (e.g., '1 1' for top-left)")
        print("- Rows and columns are numbered 1-3")
        print("- Player X goes first\n")

        while not self.game_over:
            self.print_board()
            
            # Get player move
            row, col = self.get_move()
            self.make_move(row, col)
            
            # Check for winner
            winner = self.check_winner()
            if winner:
                self.game_over = True
                self.winner = winner
                self.print_board()
                print(f"🎉 Player {winner} wins! 🎉")
                break
            
            # Check for tie
            if self.is_board_full():
                self.game_over = True
                self.print_board()
                print("🤝 It's a tie! 🤝")
                break
            
            # Switch players
            self.switch_player()

    def play_again(self):
        """Ask if players want to play again."""
        while True:
            response = input("\nDo you want to play again? (yes/no): ").strip().lower()
            if response in ['yes', 'y']:
                return True
            elif response in ['no', 'n']:
                return False
            else:
                print("Please enter 'yes' or 'no'.")


def main():
    """Main function to run the game."""
    while True:
        game = TicTacToe()
        game.play()
        
        if not game.play_again():
            print("\nThanks for playing! Goodbye!")
            break


if __name__ == "__main__":
    main()

