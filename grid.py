"""
Handles the GUI layout and user interactions with the Tic Tac Toe board.
"""

# -----------------------------
# Importing tkinter and external libraries
# -----------------------------
import tkinter as tk
from tkinter import messagebox
from gameplay import Gameplay         # Game logic
from opponent import ComputerOpponent # Computer AI moves

WIN_COLOR = "#90EE90"   # Highlight light green for winning tiles

class GridUI:
    def __init__(self, root):
        """
        Initialize the GUI window, game logic and opponent AI
        """
        self.root = root
        self.root.title("Tic Tac Toe")

        self.gameplay = Gameplay()                    # Initialize game logic
        self.opponent = ComputerOpponent(self.gameplay)  # Initialize opponent AI

        self.buttons = []   # Buttons for grid cells

        # Scoreboard label
        self.score_label = tk.Label(root, font=("Arial", 12))
        self.score_label.grid(row=0, column=0, columnspan=3)
        self.update_scoreboard()

        self.create_grid()          # Create Tic Tac Toe grid
        self.create_restart_button() # Button to restart the game

    # ---------------- UI ----------------
    def create_grid(self):
        """
        Place 9 buttons in a 3x3 grid and bind click events
        """
        for i in range(9):
            btn = tk.Button(
                self.root,
                text="",
                font=("Arial", 24),
                width=5,
                height=2,
                bg="SystemButtonFace",
                command=lambda i=i: self.player_move(i)  # Bind player move
            )
            btn.grid(row=(i // 3) + 1, column=i % 3)
            self.buttons.append(btn)

    def create_restart_button(self):
        """
        Add a button to reset the game manually
        """
        restart_btn = tk.Button(
            self.root,
            text="Restart Game",
            command=self.reset_game
        )
        restart_btn.grid(row=4, column=0, columnspan=3, sticky="we")

    def update_scoreboard(self):
        """
        Update the scoreboard display with current scores
        """
        self.score_label.config(
            text=f"Player (X): {self.gameplay.player_score}   "
                 f"Opponent (O): {self.gameplay.opponent_score}   "
                 f"Draws: {self.gameplay.draw_score}"
        )

    # ---------------- GAME FLOW ----------------
    def player_move(self, index):
        """
        Handle a player's move, then opponent move and check for winner
        """
        if self.gameplay.board[index] != "":
            return  # Ignore click on filled cell

        # Player move
        self.gameplay.board[index] = self.gameplay.PLAYER
        self.buttons[index].config(text=self.gameplay.PLAYER)

        # Check winner after player's move
        result, cells = self.gameplay.check_winner()
        if result:
            self.end_round(result, cells)
            return

        # Opponent move
        opponent_index = self.opponent.choose_move()
        self.buttons[opponent_index].config(text=self.gameplay.OPPONENT)

        # Check winner after opponent's move
        result, cells = self.gameplay.check_winner()
        if result:
            self.end_round(result, cells)

    def end_round(self, result, cells):
        """
        Highlight winning cells and delay resetting for visibility
        """
        if result != "Draw":
            self.highlight_cells(cells)

        self.root.after(800, lambda: self.finish_round(result))  # Delay reset

    def finish_round(self, result):
        """
        Update scores and show message box after a round ends
        """
        if result == self.gameplay.PLAYER:
            self.gameplay.player_score += 1
            messagebox.showinfo("Round Over", "You win!")
        elif result == self.gameplay.OPPONENT:
            self.gameplay.opponent_score += 1
            messagebox.showinfo("Round Over", "Opponent wins!")
        else:
            self.gameplay.draw_score += 1
            messagebox.showinfo("Round Over", "It's a draw!")

        self.update_scoreboard()
        self.reset_game()

    # ---------------- HELPERS ----------------
    def highlight_cells(self, cells):
        """
        Highlight the winning cells in green
        """
        for i in cells:
            self.buttons[i].config(bg=WIN_COLOR)

    def reset_game(self):
        """
        Reset the board and buttons to initial state
        """
        self.gameplay.reset_board()
        for btn in self.buttons:
            btn.config(text="", bg="SystemButtonFace")
