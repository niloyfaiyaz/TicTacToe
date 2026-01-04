"""
Computer opponent AI for Tic Tac Toe.
This AI follows a simple rule-based strategy.
"""

class ComputerOpponent:
    def __init__(self, gameplay):
        """
        Store a reference to the main game logic.

        gameplay contains:
        - board          → list of 9 cells ("" / "X" / "O")
        - PLAYER         → human symbol (e.g. "X")
        - OPPONENT       → computer symbol (e.g. "O")
        - check_winner() → function that checks the board for a winner
        """
        self.gameplay = gameplay

    def choose_move(self):
        """
        Decide where the computer should play.

        Strategy (in priority order):
        1. If the computer can win in one move → play that move
        2. If the player can win in one move → block that move
        3. Otherwise → play in the first empty cell

        Returns:
            index (0–8) of the chosen move
        """

        # Shortcut references for readability
        board = self.gameplay.board
        OPPONENT = self.gameplay.OPPONENT  # computer symbol (O)
        PLAYER = self.gameplay.PLAYER      # human symbol (X)

        # --------------------------------------------------
        # STEP 1: TRY TO WIN
        # --------------------------------------------------
        # Try placing the computer's symbol in every empty cell
        for i in range(9):

            # Only test empty cells
            if board[i] == "":

                # Temporarily place computer's symbol
                board[i] = OPPONENT

                # Check if this move wins the game
                if self.gameplay.check_winner() == OPPONENT:
                    # Winning move found → return this position
                    return i

                # Undo the temporary move
                board[i] = ""

        # --------------------------------------------------
        # STEP 2: BLOCK THE PLAYER
        # --------------------------------------------------
        # Try placing the player's symbol to see if they would win
        for i in range(9):

            # Only test empty cells
            if board[i] == "":

                # Temporarily place player's symbol
                board[i] = PLAYER

                # If player would win here, block this cell
                if self.gameplay.check_winner() == PLAYER:
                    # Replace player's symbol with computer's symbol
                    board[i] = OPPONENT
                    return i

                # Undo the temporary move
                board[i] = ""

        # --------------------------------------------------
        # STEP 3: PLAY ANY AVAILABLE MOVE
        # --------------------------------------------------
        # If no wins or blocks are needed, choose the first empty cell
        for i in range(9):
            if board[i] == "":
                board[i] = OPPONENT
                return i
