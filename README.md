# GUI Number Guessing Game

## Overview
An interactive, desktop-based number guessing application built entirely in Python. The application utilizes the `Tkinter` library for the graphical user interface and implements conditional game logic to provide real-time user feedback, state management, and input validation. 

## Features
* **Intuitive GUI:** Clean, user-friendly interface for inputting guesses.
* **Dynamic Feedback:** Instant visual responses guiding the user if their guess is too high, too low, or correct.
* **Trial Management:** Integrated logic to limit the number of user attempts, increasing game difficulty.
* **Session Control:** Automated end-of-game pop-ups prompting the user to seamlessly restart a new session or quit the application.
* **Lightweight & Fast:** ~70 lines of modular, crash-free Python code.

## Technologies Used
* **Language:** Python 3.x
* **Libraries:** `tkinter` (GUI), `random` (Game Logic)

## Installation & Setup
To run this project locally on your machine:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/muxian0/guessing_game_repo.git](https://github.com/muxian0/guessing_game_repo.git)
   ```

2. **Navigate to the project directory:**
   ```bash
   cd guessing_game_repo
   ```

3. **Run the application:**
   *(Note: Tkinter is included in the standard Python utility library, so no external `pip install` is required).*
   ```bash
   python3 guessing_game.py
   ```

## Future Roadmap
* Implement a scoring system based on the number of attempts used.
* Add difficulty levels (Easy, Medium, Hard) that adjust the random number range and attempt limits.
