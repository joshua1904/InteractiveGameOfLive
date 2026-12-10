import random

import pygame as pg

from src.Board import Board
from src.levels.levels import level1
from src.scenes.scene import Scene
from src.settings import WIDTH, HEIGHT, COLORS
from src.snake import Snake
from src.utils import is_snake_collision


class GameScene(Scene):
    def __init__(self, screen):
        super().__init__(screen)
        self.board = Board(HEIGHT, WIDTH, level1)
        self.SQUARE_WIDTH = self.screen_width / WIDTH
        self.SQUARE_HEIGHT = self.screen_height / HEIGHT
        # TODO convert width and height to settings.py
        self.snake = Snake(0, 50, 20)
        self.moves = []
        self.running = True

    def handle_events(self, events):
        for event in events:
            if event.type == pg.QUIT:
                self.running = False
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    self.running = False
                elif event.key == pg.K_LEFT:
                    self.moves.append('l')
                elif event.key == pg.K_RIGHT:
                    self.moves.append('r')
                elif event.key == pg.K_UP:
                    self.moves.append('u')
                elif event.key == pg.K_DOWN:
                    self.moves.append('d')
                if len(self.moves) > 1 and self.moves[-1] == self.moves[-2]:
                    self.moves.pop()

    def update(self):
        if not self.running:
            from src.scenes.menu import MenuScene
            return MenuScene(self.screen)
        #self.board.merge_snake(self.snake.body)
        self.board.new_gen()
        if self.moves:
            self.snake.set_direction(self.moves.pop(0))
        self.snake.move()
        if is_snake_collision(self.snake.body, self.board.map):
            from src.scenes.menu import MenuScene
            return MenuScene(self.screen)
        return self


    def draw(self):
        self.screen.fill("black")
        for i in self.snake.body:
            pg.draw.rect(self.screen, "green",
                         pg.Rect(i.x * self.SQUARE_WIDTH, i.y * self.SQUARE_WIDTH, self.SQUARE_WIDTH, self.SQUARE_WIDTH))
        for y in range(self.board.height):
            for x in range(self.board.width):
                if self.board.map[y][x] == 1:
                    pg.draw.rect(self.screen, random.choice(COLORS),
                                 pg.Rect(x * self.SQUARE_WIDTH, y * self.SQUARE_WIDTH, self.SQUARE_WIDTH, self.SQUARE_WIDTH))