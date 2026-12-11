from src.projectile import Projectile
from src.utils import Point
class Board:
    def __init__(self, height: int, width: int, start_blocks: list[Point] ):
        self.height = height
        self.width = width
        self.map = [[0 for _ in range(width)] for _ in range(height)]
        self.alive_cells_last_gen = 0
        self.alive_cells_this_gen = len(start_blocks)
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
                    if self.map[new_point.y][new_point.x] >= 1:
                        neighbours += 1
        return neighbours

    def new_gen(self):
        new_gen = []
        alive_cells = 0
        for y in range(self.height):
            row = []
            for x in range(self.width):
                cell_age = self.map[y][x]
                neighbours = self.get_neighbours(Point(x, y))
                if neighbours == 3 and not cell_age:
                    row.append(cell_age + 1)
                    alive_cells += 1
                elif neighbours in (2, 3) and cell_age:
                    alive_cells += 1
                    row.append(cell_age + 1)
                else:
                    row.append(0)


            new_gen.append(row)
        self.alive_cells_last_gen = self.alive_cells_this_gen
        self.alive_cells_this_gen = alive_cells
        self.map = new_gen


    def merge_projectile(self, projectiles: list[Projectile]):
        for projectile in filter(lambda x: x.alive, projectiles):
            if self.map[projectile.location.y][projectile.location.x] > 0:
                projectile.alive = False
                continue
            self.map[projectile.location.y][projectile.location.x] = 1



    def was_explosion_gen(self):
        return self.alive_cells_last_gen + self.alive_cells_last_gen * 0.1< self.alive_cells_this_gen
    def was_shrunk_gen(self):
       #return self.alive_cells_last_gen > self.alive_cells_this_gen + self.alive_cells_this_gen * 0.3
       return False # until i have a good sound