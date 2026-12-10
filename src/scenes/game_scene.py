import random

import pygame as pg

import projectile
from Board import Board
from settings import BACKGROUND_COLOR, CELL_COLORS_BY_AGE, MAX_AGE_FOR_COLOR
from src.Board import Board
from src.levels.levels import levels
from src.scenes.scene import Scene
from src.settings import WIDTH, HEIGHT, COLORS
from src.snake import Snake
from src.utils import is_snake_collision


class GameScene(Scene):
    def __init__(self, screen, level: int):
        super().__init__(screen)
        if not pg.mixer.get_init():
            pg.mixer.init()

            # Load sound effects once (update paths to match your assets folder)
        self.shoot_sound = pg.mixer.Sound("files/sounds/shoot.mp3")
        self.more_kills_sound = pg.mixer.Sound("files/sounds/damage.wav")
        self.more_births_sound = pg.mixer.Sound("files/sounds/portal.wav")
        self.more_kills_sound.set_volume(0.3)
        self.more_births_sound.set_volume(0.3)
        self.shoot_sound.set_volume(0.5)
        self.board = Board(HEIGHT, WIDTH, levels[level])
        self.SQUARE_WIDTH = self.screen_width / WIDTH
        self.SQUARE_HEIGHT = self.screen_height / HEIGHT
        # TODO convert width and height to settings.py
        self.snake = Snake(0, 2, 20)
        self.moves = []
        self.running = True
        self.projectiles = []
        self.tick = 0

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
                elif event.key == pg.K_SPACE:
                    self.projectiles.append(
                        projectile.Projectile(self.snake.head.point_after_move(self.snake.direction), self.snake.direction))
                    self.shoot_sound.play()
                if len(self.moves) > 1 and self.moves[-1] == self.moves[-2]:
                    self.moves.pop()


    def update(self):
        if not self.running:
            from src.scenes.menu import MenuScene
            return MenuScene(self.screen)
        self.board.merge_projectile(self.projectiles)
        self.board.new_gen()
        if self.board.was_explosion_gen():
            self.more_births_sound.play()
        if self.board.was_shrunk_gen():
            self.more_kills_sound.play()

        if self.tick % 2 == 0:
            if self.moves:
                self.snake.set_direction(self.moves.pop(0))
            self.snake.move()
        for projectile in self.projectiles:
            projectile.move()
        if is_snake_collision(self.snake.body, self.board.map):
            from src.scenes.menu import MenuScene
            return MenuScene(self.screen)
        self.tick += 1
        return self


    def draw(self):
        self.screen.fill(BACKGROUND_COLOR)
        for i in self.snake.body:
            pg.draw.rect(self.screen, "green",
                         pg.Rect(i.x * self.SQUARE_WIDTH, i.y * self.SQUARE_WIDTH, self.SQUARE_WIDTH, self.SQUARE_WIDTH))
        for i in self.projectiles:
            if not i.alive:
                continue
            pg.draw.rect(self.screen, "orange",
                         pg.Rect(i.location.x * self.SQUARE_WIDTH, i.location.y * self.SQUARE_WIDTH, self.SQUARE_WIDTH,
                                 self.SQUARE_WIDTH))
        for y in range(self.board.height):
            for x in range(self.board.width):

                age = self.board.map[y][x]

                if age >= 1:
                    print(age)
                    color = CELL_COLORS_BY_AGE[age] if age <= MAX_AGE_FOR_COLOR else CELL_COLORS_BY_AGE["default"]
                    pg.draw.rect(self.screen, color,
                                 pg.Rect(x * self.SQUARE_WIDTH, y * self.SQUARE_WIDTH, self.SQUARE_WIDTH, self.SQUARE_WIDTH))
