from collections import defaultdict

from objects.object import Object
from settings import WIDTH, HEIGHT, CELL_COLORS_BY_AGE, MAX_AGE_FOR_COLOR
from objects.projectile import Projectile
from src.utils import Point, cell_rect
import pygame as pg


class Board(Object):
    def __init__(self, height: int, width: int, start_blocks: list[Point]):
        self.height = height
        self.width = width
        self.map = defaultdict(int)
        for i in start_blocks:
            self.map[i] = 1
        self.alive_cells_last_gen = 0
        self.alive_cells_this_gen = len(start_blocks)

    def get_neighbours(self, point: Point) -> tuple[int, set]:
        neighbours = 0
        empty_neighbours = set()
        for y in range(-1, 2):
            for x in range(-1, 2):
                new_point = Point(x + point.x, y + point.y)
                if new_point == point:
                    continue
                if not (0 <= new_point.x < WIDTH and 0 <= new_point.y < HEIGHT):
                    continue
                if new_point in self.map:
                    neighbours += 1
                else:
                    empty_neighbours.add(new_point)

        return neighbours, empty_neighbours

    def new_gen(self):
        new_gen = defaultdict(int)
        alive_cells = 0
        empty_neighbours = set()
        for cell, age in self.map.items():
            neighbours, points_empty_neighbours = self.get_neighbours(cell)
            empty_neighbours |= points_empty_neighbours
            if neighbours in (2, 3):
                alive_cells += 1
                new_gen[cell] = age + 1
        for cell in empty_neighbours:
            neighbours, _ = self.get_neighbours(cell)
            if neighbours == 3:
                new_gen[cell] = 1
                alive_cells += 1
        self.alive_cells_last_gen = self.alive_cells_this_gen
        self.alive_cells_this_gen = alive_cells
        self.map = new_gen

    def merge_projectile(self, projectiles: list[Projectile]):
        for projectile in projectiles:
            if projectile.location in self.map:
                projectile.alive = False
                continue
            self.add_point(projectile.location)

    def add_point(self, point: Point):
        self.map[point] = 1

    def was_explosion_gen(self):
        return (
            self.alive_cells_last_gen + self.alive_cells_last_gen * 0.20
            < self.alive_cells_this_gen
        )

    def was_shrunk_gen(self):
        # return self.alive_cells_last_gen > self.alive_cells_this_gen + self.alive_cells_this_gen * 0.3
        return False  # until i have a good sound

    def draw(self, screen, square_width: int):
        for cell, age in self.map.items():
            if age >= 1:
                color = (
                    CELL_COLORS_BY_AGE[age]
                    if age <= MAX_AGE_FOR_COLOR
                    else CELL_COLORS_BY_AGE["default"]
                )
                pg.draw.rect(
                    screen,
                    color,
                    cell_rect(cell.x, cell.y, square_width, square_width),
                )


b = Board(10, 10, [Point(2, 2), Point(3, 2), Point(4, 2)])
b.new_gen()
