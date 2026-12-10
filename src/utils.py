from dataclasses import dataclass
from src.settings import WIDTH, HEIGHT

@dataclass(frozen=True)
class Point:
    x: int
    y: int
    @property
    def point_after_right(self) -> "Point":
        if self.x == WIDTH - 1:
            return Point(0, self.y)
        return Point(self.x + 1, self.y)
    @property
    def point_after_left(self) -> "Point":
        if self.x == 0:
            return Point(WIDTH - 1, self.y)
        return Point(self.x -  1, self.y)
    @property
    def point_after_up(self) -> "Point":
        if self.y == 0:
            return Point(self.x, HEIGHT - 1)
        return Point(self.x, self.y -1)
    @property
    def point_after_down(self) -> "Point":
        if self.y == HEIGHT - 1:
            return Point(self.x, 0)
        return Point(self.x, self.y + 1)

    def point_after_move(self, direction: str) -> "Point":
        match direction:
            case "r":
                return self.point_after_right
            case "l":
                return self.point_after_left
            case "u":
                return self.point_after_up
            case "d":
                return self.point_after_down
        return self


def is_snake_collision(body: list[Point], grid: list[list[int]]) -> bool:
    for part in body:
        print(part)
        if grid[part.y][part.x]:
            return True
    return len(body) != len(set(body))

