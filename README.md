+# Rock, Paper, Scissors Game

A beginner-friendly, command-line **Rock, Paper, Scissors** game built with Python. Play against the computer, receive instant results, and start another round without restarting the program.

## Features

- Play against a computer opponent with randomly selected moves.
- Choose a move using a simple numbered menu.
- Validate user input and handle invalid choices gracefully.
- Detect wins, losses, and ties.
- Replay multiple rounds in one session.
- Keep the game logic organized into reusable functions.

## Requirements

- Python 3.8 or later
- No third-party packages are required.

## Getting Started

1. Clone this repository:

   ```bash
   git clone https://github.com/suyash200247/rock-paper-scissor-python.git
   ```

2. Move into the project directory:

   ```bash
   cd rock-paper-scissors
   ```

3. Run the game:

   ```bash
   python main.py
   ```

   On some systems, you may need to use `python3 main.py` instead.

## How to Play

1. Run the program.
2. Enter `1` for Rock, `2` for Paper, or `3` for Scissors.
3. The computer randomly selects its move.
4. The program displays both moves and announces the result.
5. Enter `y` to play another round or `n` to exit.

## Rules

- Rock beats Scissors.
- Scissors beats Paper.
- Paper beats Rock.
- Matching moves result in a tie.

## Project Structure

```text
rock-paper-scissors/
├── main.py       # Game logic and command-line interface
├── README.md     # Project overview and instructions
└── .gitignore    # Files Git should ignore
```

## Python Concepts Demonstrated

- **Functions:** Break the program into smaller, reusable tasks.
- **Dictionaries:** Map menu options to their corresponding moves.
- **Conditionals:** Apply the game rules and determine the result.
- **Loops:** Keep the game running and validate user input.
- **Random module:** Generate the computer's move.
- **Input validation:** Handle unexpected user entries safely.
- **Main guard:** Prevent the game from starting when the file is imported as a module.
