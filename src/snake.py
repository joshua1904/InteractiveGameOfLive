from src.settings import WIDTH, HEIGHT
from src.utils import Point

directions = "rlud"

conflicts = {"r": "l", "l": "r", "u": "d", "d": "u"}

class Snake:
    def __init__(self, x: int, y: int, length= 2):

        self.body: list[Point] = [Point(x + i, y) for i in range(length)]
        self.body.reverse()
        self.direction = directions[0]
    @property
    def head(self) -> Point:
        return self.body[0]
    def move(self):
        new_head = self.head.point_after_move(self.direction)
        self.body.pop()
        self.body.insert(0, new_head)
    def set_direction(self, direction: str):
        if conflicts[self.direction] != direction:
            self.direction = direction
