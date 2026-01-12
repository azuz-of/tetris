# Tetris

A classic Tetris game implementation in Python using the `curses` library for terminal-based gameplay.

## Features

- **Classic Tetris gameplay** with all 7 standard tetromino pieces (I, O, T, S, Z, J, L)
- **Piece rotation** - 4 rotations per piece
- **Line clearing** - Automatically removes completed lines and awards points
- **Score tracking** - 100 points per cleared line
- **Smooth falling pieces** - Automatic gravity with configurable fall speed
- **Real-time controls** - Responsive keyboard input
- **Game over detection** - Detects when the board is full
- **Clean terminal UI** - Border, score display, and control instructions

## Requirements

- Python 3.x
- `curses` library (included in Python standard library on Unix/Linux/macOS)

### Windows Users

On Windows, you may need to install `windows-curses`:

```bash
pip install windows-curses
```

## Installation

1. Clone or download this repository
2. Ensure Python 3.x is installed
3. (Windows only) Install `windows-curses` if needed

## How to Run

Simply run the main script:

```bash
python main.py
```

## Controls

- **← (Left Arrow)** - Move piece left
- **→ (Right Arrow)** - Move piece right
- **↑ (Up Arrow)** - Rotate piece clockwise
- **↓ (Down Arrow)** - Soft drop (move piece down faster)
- **Space** - Hard drop (instantly drop piece to bottom)
- **q** - Quit game

## Game Mechanics

### Board
- Board size: 10 columns × 20 rows
- Pieces spawn at the top center of the board
- Pieces fall automatically every 0.5 seconds

### Scoring
- **100 points** per cleared line
- Multiple lines cleared at once are scored separately

### Game Over
- Game ends when a new piece cannot spawn (board is full)
- Press any key after game over to exit

## Code Structure

The game is implemented in a single file (`main.py`) with the following key components:

- **`SHAPES`** - Dictionary containing all 7 tetromino types with their 4 rotations
- **`new_piece()`** - Creates a new random piece at the starting position
- **`cells(piece)`** - Generator function that yields board coordinates for a piece's filled cells
- **`collides(board, piece, dx, dy, drot)`** - Checks if a piece would collide with walls or existing blocks
- **`lock_piece(board, piece)`** - Locks a piece onto the board when it can't fall further
- **`clear_lines(board)`** - Removes completed lines and returns the new board and cleared count
- **`draw(stdscr, board, piece, score)`** - Renders the game state to the terminal
- **`game(stdscr)`** - Main game loop handling input, gravity, and game logic
- **`main()`** - Entry point using `curses.wrapper()` for proper terminal setup

## How It Works

1. The game initializes an empty board and spawns a random piece
2. The piece falls automatically due to gravity
3. Player can move, rotate, or drop the piece using keyboard controls
4. When a piece can't fall further, it locks onto the board
5. Completed lines are cleared and the player earns points
6. A new piece spawns and the cycle continues
7. Game ends when the spawn position is blocked

## Technical Details

- Uses `curses` library for terminal manipulation
- Non-blocking input for smooth gameplay
- Cursor is hidden for cleaner display
- Screen is redrawn every frame (~50 FPS with 0.02s sleep)
- Collision detection prevents invalid moves

## License

This is a simple educational project. Feel free to use and modify as needed.
