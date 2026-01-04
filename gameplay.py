"""
Handles the core game logic and scoreboard.
"""

class Gameplay:
    def __init__(self):
        """
        Initialize players, empty board and scoreboard
        """
        self.PLAYER = "X"         # Player symbol
        self.OPPONENT = "O"       # Opponent symbol

        self.board = [""] * 9     # 3x3 Tic Tac Toe board flattened

        # Scores
        self.player_score = 0
        self.opponent_score = 0
        self.draw_score = 0

    def reset_board(self):
        """
        Reset the board to empty for a new round
        """
        self.board = [""] * 9

    def check_winner(self):
        """
        Check the board for a winning condition or draw
        Returns:
            winner symbol ("X"/"O"), "Draw" or None
            winning cells (list of indices)
        """
        winning_patterns = [
            (0,1,2), (3,4,5), (6,7,8),  # Rows
            (0,3,6), (1,4,7), (2,5,8),  # Columns
            (0,4,8), (2,4,6)            # Diagonals
        ]

        # Check all winning patterns
        for pattern in winning_patterns:
            a, b, c = pattern
            if self.board[a] == self.board[b] == self.board[c] != "":
                return self.board[a], list(pattern)

        # Draw scenario
        if "" not in self.board:
            return "Draw", []

        return None, []  # Game continues
