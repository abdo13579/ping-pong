# Ping Pong Game

A classic two-player Ping Pong game built in Python using the standard `turtle` graphics library. 

This game features a vintage terminal-style interface where players compete to score points by bouncing a ball past their opponent's paddle.

---

## Features
- **Two-Player Local Multiplayer**: Split-keyboard controls for competitive play.
- **Real-Time Scoreboard**: Tracks scores for both players (Green vs. Blue) at the top of the screen.
- **Dynamic Physics**: Ball velocity and direction updates upon collision with paddles or window borders.
- **Responsive Controls**: Real-time keyboard input handling.

---

## Controls

| Player | Color | Move Up | Move Down |
| :--- | :--- | :--- | :--- |
| **Player 1 (Left)** | Green | <kbd>W</kbd> | <kbd>S</kbd> |
| **Player 2 (Right)** | Blue | <kbd>▲ Up Arrow</kbd> | <kbd>▼ Down Arrow</kbd> |

---

## How to Play

1. **Start the Game**: Run the Python script.
2. **Move Your Paddles**: Use the key controls to slide your paddle up and down to block the ball.
3. **Scoring**:
   - If the ball passes the blue paddle on the right, the **Green Player** (Left) scores a point.
   - If the ball passes the green paddle on the left, the **Blue Player** (Right) scores a point.
4. **Resets**: After a point is scored, the ball resets to the center and launches in the opposite direction.

---

## Requirements

- **Python 3.x**
- **Tkinter/Turtle Graphics Library** (usually comes pre-installed with standard Python distributions on Windows and macOS. On Linux, you might need to install it via your package manager, e.g., `sudo apt-get install python3-tk`).

---

## How to Run

1. Open your terminal or command prompt.
2. Navigate to the project directory:
   ```bash
   cd "/Volumes/TOSHIBA MQ0/Projects/Python programs"
   ```
3. Run the game using python:
   ```bash
   python3 ping_pong.py
   ```
