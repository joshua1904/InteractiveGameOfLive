
from utils import Point
class Board:
    def __init__(self, height: int, width: int, start_blocks: list[Point] ):
        self.height = height
        self.width = width
        self.map = [[0 for _ in range(width)] for _ in range(height)]
        for point in start_blocks:
            self.map[point.y][point.x] = 1
        print(self.map)

    def get_neighbours(self, point: Point) -> int:
        neighbours = 0
        for y in range(-1, 2):
            for x in range(-1, 2):
                new_point = Point(x + point.x, y + point.y)
                if new_point == point:
                    continue
                if new_point.x >= 0 and new_point.y>= 0 and new_point.x < len(self.map[0]) and new_point.y< len(self.map):
                    if self.map[new_point.y][new_point.x] == 1:
                        neighbours += 1
        return neighbours

    def new_gen(self):
        new_gen = []
        for y in range(self.height):
            row = []
            for x in range(self.width):
                cell_alive = self.map[y][x]
                neighbours = self.get_neighbours(Point(x, y))
                if neighbours == 3 and not cell_alive:
                    row.append(1)
                elif neighbours in (2, 3) and cell_alive:
                    row.append(1)
                else:
                    row.append(0)


            new_gen.append(row)
        self.map = new_gen


    def merge_snake(self, body: list[Point]):
        for i in body:
            print(i)
            print(len(self.map))
            self.map[i.y][i.x] = 1