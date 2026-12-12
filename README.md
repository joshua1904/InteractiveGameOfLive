# Interactive Game of Life

## The Game
You are a snake in a grid with a Game of Life simulation. Your goal is to interrupt this simulation by manipulating it so that no cells survive.

## Setup with `uv`
1. Set your Screen Aspect Ratio (e.g., 16:9) in settings.py (sorry not automated yet)
2. Initialize the project, install `pygame`, and run the game:
```bash
uv init
uv add pygame
uv run python -m main
```

## How to Play
### Menu
Choose the level with the left and right arrow keys. If you want to play the selected level, press **Space**
Press **TAB** to switch between normal level mode, and endless level mode

### Gameplay
- Use the arrow keys or wasd to select the direction of the snake.
- Use the **Space** key to fire a projectile. It will be viewed as a living cell in the Game of Life simulation.
- Don't get hit by yourself or the Game of Life cells.