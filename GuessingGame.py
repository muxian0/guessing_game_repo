import random
import tkinter as tk
from tkinter import messagebox

class GuessingGameGUI:
    """"""
    def __init__(self, master):
        self.master = master
        master.title("Guessing Game")

        # game state
        self.secret_number = random.randint(1, 100)
        self.play_count = 0
        self.play_limit = 10

        # UI elements
        self.label = tk.Label(master, text="Guess the number between 1 and 100:")
        self.label.pack(padx=100, pady=10)

        self.entry = tk.Entry(master)
        self.entry.pack(padx=10, pady=(0, 10))
        self.entry.bind('<Return>', self.check_guess)

        self.button = tk.Button(master, text="Submit", command=self.check_guess)
        self.button.pack(padx=10, pady=(0, 10))

        self.status = tk.Label(master, text="You have 10 guesses.")
        self.status.pack(padx=10, pady=(0, 10))

        # Play again / Quit controls (hidden until game ends)
        self.controls_frame = tk.Frame(master)
        self.controls_frame.pack(padx=10, pady=10)

        self.play_again_btn = tk.Button(self.controls_frame, text="Play Again", command=self.play_again)
        self.play_again_btn.pack(side=tk.LEFT, padx=5)
        self.play_again_btn.pack_forget()

        self.quit_btn = tk.Button(self.controls_frame, text="Quit", command=master.quit)
        self.quit_btn.pack(side=tk.LEFT, padx=5)
        self.quit_btn.pack_forget()

    def check_guess(self, event=None):
        if self.play_count >= self.play_limit:
            return

        guess_text = self.entry.get().strip()
        if not guess_text.isdigit():
            messagebox.showwarning("Invalid input", "Please enter a valid integer.")
            return

        guess = int(guess_text)
        self.play_count += 1
        remaining = self.play_limit - self.play_count

        if guess == self.secret_number:
            messagebox.showinfo("Congratulations!", "You guessed the number! 🥳")
            self.end_game()
            return

        # feedback based on remaining chances
        if self.play_count == self.play_limit - 1:
            hint = "last chance!!"
        elif self.play_count == self.play_limit:
            hint = "game over😭"
        else:
            hint = "Try again."

        if guess < self.secret_number:
            feedback = f"Too low, {hint}"
        else:
            feedback = f"Too high, {hint}"

        self.status.config(text=f"{feedback} (remaining guesses: {remaining})")

        if self.play_count >= self.play_limit:
            messagebox.showinfo("Game over", f"You've run out of guesses. The number was {self.secret_number}.")
            self.end_game()

        self.entry.delete(0, tk.END)

    def end_game(self):
        self.entry.config(state='disabled')
        self.button.config(state='disabled')
        # reveal controls
        self.play_again_btn.pack(side=tk.LEFT, padx=5)
        self.quit_btn.pack(side=tk.LEFT, padx=5)

    def play_again(self):
        # reset game state
        self.secret_number = random.randint(1, 100)
        self.play_count = 0
        self.entry.config(state='normal')
        self.button.config(state='normal')
        self.status.config(text="You have 10 guesses.")
        self.entry.delete(0, tk.END)
        # hide controls until next end
        self.play_again_btn.pack_forget()
        self.quit_btn.pack_forget()


def main():
    root = tk.Tk()
    game = GuessingGameGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()
