# Interactive Game of Life

## The Game
You are a snake in a grid with a Game of Life simulation. Your goal is to interrupt this simulation by manipulating it so that no cells survive.

## Setup with `uv`

2. Initialize the project, install `pygame`, and run the game:
```bash
uv init
uv add pygame
uv run python -m src.game
```

## How to Play
### Menu
Choose the level with the left and right arrow keys. If you want to play the selected level, press **Space**.

### Gameplay
- Use the arrow keys to select the direction of the snake.
- Use the **Space** key to fire a projectile. It will be viewed as a living cell in the Game of Life simulation.
- Don't get hit by yourself or the Game of Life cells.