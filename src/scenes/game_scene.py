import time

import pygame as pg

from settings import GRID_COLOR
from src.projectile import Projectile

from src.settings import BACKGROUND_COLOR, CELL_COLORS_BY_AGE, MAX_AGE_FOR_COLOR, SNAKE_COLOR, PROJECTILE_COLOR, BASE_FONT, \
    HUD_TEXT_COLOR
from src.Board import Board
from src.levels.levels import levels
from src.scenes.scene import Scene
from src.settings import WIDTH, HEIGHT, COLORS
from src.snake import Snake
from src.utils import is_snake_collision


class GameScene(Scene):
    def __init__(self, screen, level: int):
        super().__init__(screen)
        self.shoot_sound = pg.mixer.Sound("src/files/sounds/shoot.mp3")
        self.more_kills_sound = pg.mixer.Sound("src/files/sounds/damage.wav")
        self.more_births_sound = pg.mixer.Sound("src/files/sounds/portal.wav")
        self.more_kills_sound.set_volume(0.3)
        self.more_births_sound.set_volume(0.3)
        self.shoot_sound.set_volume(0.5)
        self.board = Board(HEIGHT, WIDTH, levels[level])
        self.SQUARE_WIDTH = self.screen_width / WIDTH
        self.snake = Snake(0, 2, 15)
        self.moves = []
        self.running = True
        self.projectiles = []
        self.tick = 0
        self.start_time = time.time()
        self.projectile_count = 0
        self.level = level
        self.background = self.get_grid_background()

    def handle_events(self, events):
        for event in events:
            if event.type == pg.QUIT:
                self.running = False
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    self.running = False
                elif event.key == pg.K_LEFT or event.key == pg.K_a:
                    self.moves.append('l')
                elif event.key == pg.K_RIGHT or event.key == pg.K_d:
                    self.moves.append('r')
                elif event.key == pg.K_UP or event.key == pg.K_w:
                    self.moves.append('u')
                elif event.key == pg.K_DOWN or event.key == pg.K_s:
                    self.moves.append('d')
                elif event.key == pg.K_SPACE:
                    self.projectiles.append(
                        Projectile(self.snake.head.point_after_move(self.snake.direction), self.snake.direction))
                    self.shoot_sound.play()
                    self.projectile_count += 1
                if len(self.moves) > 1 and self.moves[-1] == self.moves[-2]:
                    self.moves.pop()


    def update(self):
        if not self.running:
            from src.scenes.menu_scene import MenuScene
            return MenuScene(self.screen)
        self.projectiles = [i for i in self.projectiles if i.alive]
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
            from src.scenes.end_scene import EndScene
            return EndScene(self.screen, self.level, False, self.projectile_count)
        if self.board.alive_cells_this_gen == 0:
            from src.scenes.end_scene import EndScene
            return EndScene(self.screen, self.level, True, self.projectile_count)
        self.tick += 1
        return self


    def draw(self):
        self.screen.blit(self.background, (0, 0))

        # draw snake
        for i in self.snake.body:
            pg.draw.rect(
                self.screen,
                SNAKE_COLOR,
                self.cell_rect(i.x, i.y, self.SQUARE_WIDTH, self.SQUARE_WIDTH),
            )

        # draw projectiles
        for i in self.projectiles:
            if not i.alive:
                continue
            pg.draw.rect(
                self.screen,
                PROJECTILE_COLOR,
                self.cell_rect(i.location.x, i.location.y, self.SQUARE_WIDTH, self.SQUARE_WIDTH),
            )

        # draw cells
        for cell, age in self.board.map.items():
            if age >= 1:
                color = CELL_COLORS_BY_AGE[age] if age <= MAX_AGE_FOR_COLOR else CELL_COLORS_BY_AGE["default"]
                pg.draw.rect(
                    self.screen,
                    color,
                    self.cell_rect(cell.x, cell.y, self.SQUARE_WIDTH, self.SQUARE_WIDTH),
                )
        self.draw_text_overlay(self.screen)
    def draw_text_overlay(self, screen):
        text_surf = BASE_FONT.render(f"Score: {self.projectile_count}", True, HUD_TEXT_COLOR)
        text_rect = text_surf.get_rect(topright=(self.screen_width - 10, 10))
        screen.blit(text_surf, text_rect)

    def cell_rect(self, gx: int, gy: int, cell_w: float, cell_h: float, overlap: int = 0) -> pg.Rect:
        left = int(round(gx * cell_w))
        top = int(round(gy * cell_h))
        right = int(round((gx + 1) * cell_w)) + overlap
        bottom = int(round((gy + 1) * cell_h)) + overlap
        return pg.Rect(left, top, max(1, right - left), max(1, bottom - top))
    def get_grid_background(self):
        bg = pg.Surface((self.screen_width, self.screen_height))
        bg.fill(BACKGROUND_COLOR)
        for i in range(WIDTH):
            pg.draw.line(bg, GRID_COLOR, (self.SQUARE_WIDTH * i, 0), (self.SQUARE_WIDTH * i, self.screen_height) )
        for i in range(HEIGHT):
            pg.draw.line(bg, GRID_COLOR, (0, i * self.SQUARE_WIDTH), (self.screen_width, i * self.SQUARE_WIDTH) )
        return bg