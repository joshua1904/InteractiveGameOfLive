# Example file showing a basic pg "game loop"
import random

import pygame as pg

from src.Board import Board
from src.levels.levels import level1
from src.settings import WIDTH, HEIGHT
from src.snake import Snake
from src.utils import Point, is_snake_collision

## pg setup
colors = [
    "#00F5D4",  # Neon Cyan / Mint
    "#FF2A85",  # Hot Magenta / Pink
    "#9B5DE5",  # Electric Violet
    "#00BBF9",  # Bright Sky Blue
    "#FEE440",  # Laser Yellow (sparsam als Akzent)
]

pg.init()
#screen = pg.display.set_mode((0, 0), pg.FULLSCREEN)
screen = pg.display.set_mode((1280, 720))
screen_width, screen_height = screen.get_size()

clock = pg.time.Clock()
running = True

start_blocks = [
    Point(49, 50),
    Point(50, 50),
    Point(51, 50),
]

board = Board(HEIGHT, WIDTH, level1)
SQUARE_WIDTH = screen_width / WIDTH
SQUARE_HEIGHT = screen_height / HEIGHT
# TODO convert width and height to settings.py
snake = Snake(0, 50, 20)
moves = []

while running:
    screen.fill("black")
    pg.draw.rect(screen, "green", pg.Rect(5 * SQUARE_WIDTH, 50 * SQUARE_HEIGHT, SQUARE_WIDTH, SQUARE_HEIGHT) )
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                running = False
            elif event.key == pg.K_LEFT:
                moves.append('l')
            elif event.key == pg.K_RIGHT:
                moves.append('r')
            elif event.key == pg.K_UP:
                moves.append('u')
            elif event.key == pg.K_DOWN:
                moves.append('d')
            if len(moves) > 1 and moves[-1] == moves[-2]:
                moves.pop()
    for i in snake.body:
        pg.draw.rect(screen, "green",
                         pg.Rect(i.x * SQUARE_WIDTH, i.y * SQUARE_WIDTH, SQUARE_WIDTH, SQUARE_WIDTH))
    for y in range(board.height):
        for x in range(board.width):
            if board.map[y][x] == 1:
                pg.draw.rect(screen, random.choice(colors), pg.Rect(x * SQUARE_WIDTH, y * SQUARE_WIDTH, SQUARE_WIDTH, SQUARE_WIDTH))
    board.merge_snake(snake.body)
    board.new_gen()
    if moves:
        snake.set_direction(moves.pop(0))
    snake.move()
    if is_snake_collision(snake.body, board.map):
        #running = False
        #screen.fill("purple")
        pass

    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pg.display.flip()

    clock.tick(20)  # limits FPS to 60

pg.quit()