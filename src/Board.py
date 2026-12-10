from projectile import Projectile
from utils import Point
class Board:
    def __init__(self, height: int, width: int, start_blocks: list[Point] ):
        self.height = height
        self.width = width
        self.map = [[0 for _ in range(width)] for _ in range(height)]
        self.kills_in_gen = 0
        self.births_in_gen = 0
        for point in start_blocks:
            self.map[point.y][point.x] = 1


    def get_neighbours(self, point: Point) -> int:
        neighbours = 0
        for y in range(-1, 2):
            for x in range(-1, 2):
                new_point = Point(x + point.x, y + point.y)
                if new_point == point:
                    continue
                if 0 <= new_point.x < len(self.map[0]) and 0 <= new_point.y < len(self.map):
                    if self.map[new_point.y][new_point.x] == 1:
                        neighbours += 1
        return neighbours

    def new_gen(self):
        self.kills_in_gen = 0
        self.births_in_gen = 0
        new_gen = []
        for y in range(self.height):
            row = []
            for x in range(self.width):
                cell_alive = self.map[y][x]
                neighbours = self.get_neighbours(Point(x, y))
                if neighbours == 3 and not cell_alive:
                    row.append(1)
                    self.births_in_gen += 1
                elif neighbours in (2, 3) and cell_alive:
                    row.append(1)
                elif neighbours > 3 and cell_alive:
                    row.append(0)
                    self.kills_in_gen += 1
                else:
                    row.append(0)


            new_gen.append(row)
        self.map = new_gen


    def merge_projectile(self, projectiles: list[Projectile]):
        for projectile in filter(lambda x: x.alive, projectiles):
            self.map[projectile.location.y][projectile.location.x] = 1

    def was_explosion_gen(self):
        if self.kills_in_gen == 0 and self.births_in_gen > 3:
            return True
        if self.kills_in_gen != 0:
            return self.births_in_gen / (self.births_in_gen + self.kills_in_gen)  > 0.8
        return False
    def was_shrunk_gen(self):
        if self.births_in_gen == 0 and self.kills_in_gen > 3:
            return True
        if self.births_in_gen != 0:
            return self.kills_in_gen / (self.births_in_gen + self.kills_in_gen) > 0.7
        return False