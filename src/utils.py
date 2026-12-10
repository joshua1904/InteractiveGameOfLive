from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    x: int
    y: int

def is_snake_collision(body: list[Point], grid: list[list[int]]) -> bool:
    for part in body:
        if grid[part.y][part.x]:
            return True
    return len(body) != len(set(body))

