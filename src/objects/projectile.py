from objects.object import Object
from settings import PROJECTILE_COLOR
from src.utils import Point
import pygame as pg


class Projectile(Object):
    def __init__(self, point: Point, direction: str, timer: int = 10):
        self.location = point
        self.direction = direction
        self.timer = timer
        self.alive = True

    def move(self):
        if self.timer > 0:
            self.location = self.location.point_after_move(self.direction)

            self.timer -= 1
        else:
            self.alive = False

    def draw(self, screen, square_width: int):
        pg.draw.circle(
            screen,
            PROJECTILE_COLOR,
            (
                self.location.x * square_width + square_width / 3,
                self.location.y * square_width + square_width / 2,
            ),
            square_width / 3,
        )
