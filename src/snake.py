from urllib.request import build_opener

from src.utils import Point

directions = "rlud"

conflicts = {"r": "l", "l": "r", "u": "d", "d": "u"}

class Snake:
    def __init__(self, x, y, board_width: int, board_height: int):
        self.body: list[Point] = [Point(x, y), Point(x + 1, y)]
        self.direction = directions[0]
        self.board_width = board_height
        self.board_height = board_height
        self.move_map = {"r": self._new_head_right, "l": self._new_head_left(), "u": self._new_head_up(), "d": self._new_head_down()}

    def move(self):
        match self.direction:
            case "r":
                new_head = self._new_head_right()
            case "l":
                new_head = self._new_head_left()
            case "u":
                new_head = self._new_head_up()
            case "d":
                new_head = self._new_head_down()
        self.body.pop()
        self.body.insert(0, new_head)



    def _new_head_right(self) -> Point:
        head_pos = self.body[0]
        if head_pos.x == self.board_width - 1:
            return Point(0, head_pos.y)
        return Point(head_pos.x + 1, head_pos.y)

    def _new_head_left(self) -> Point:
        head_pos = self.body[0]
        if head_pos.x == 0:
            return  Point(self.board_width - 1, head_pos.y)
        return Point(head_pos.x -1, head_pos.y)
    def _new_head_up(self) -> Point:
        head_pos = self.body[0]
        if head_pos.y == 0:
            return Point(head_pos.x, self.board_height - 1)
        return Point(head_pos.x, head_pos.y -1)
    def _new_head_down(self) -> Point:
        head_pos = self.body[0]
        if head_pos.y == self.board_height - 1:
            return Point(head_pos.x, 0)
        return Point(head_pos.x, head_pos.y + 1)
    def set_direction(self, direction: str):
        if conflicts[self.direction] != direction:
            self.direction = direction
