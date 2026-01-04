"""
Main entry point of the Tic Tac Toe application.
Uses Tkinter to create the GUI and run the game.
"""

# -----------------------------
# Importing tkinter and external libraries
# -----------------------------
import tkinter as tk
from grid import GridUI  # UI handling and game flow

# -----------------------------
# Running the game
# -----------------------------
if __name__ == "__main__":
    root = tk.Tk()        # Initialize the Tkinter root window
    GridUI(root)          # Instantiate the GridUI to display the board
    root.mainloop()       # Start the Tkinter event loop
