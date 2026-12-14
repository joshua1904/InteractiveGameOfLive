import json
from dataclasses import dataclass
from pathlib import Path
import pygame as pg
from src.settings import WIDTH, HEIGHT

SCORE_HIGHSCORE_KEY = "SCORE"
ENDLESS_HIGHSCORE_KEY = "ENDLESS"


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
        return Point(self.x - 1, self.y)

    @property
    def point_after_up(self) -> "Point":
        if self.y == 0:
            return Point(self.x, HEIGHT - 1)
        return Point(self.x, self.y - 1)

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


def is_snake_collision(body: list[Point], grid: dict[Point, int]) -> bool:
    for part in body:
        if part in grid:
            return True
    return len(body) != len(set(body))


def write_highscore(data: dict):
    with open("src/game_data/highscore.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=True)


def load_highscores():
    save_dir = Path("game_data")
    if not save_dir.exists():
        save_dir.mkdir(parents=True, exist_ok=True)
    if not Path("src/game_data/highscore.json").exists():
        write_highscore({})
    with open("src/game_data/highscore.json", "r", encoding="utf-8") as f:
        return json.load(f)


def get_from_highscore_normal(data: dict, level: int) -> int:
    if str(level) in data:
        if SCORE_HIGHSCORE_KEY in data[str(level)]:
            return data[str(level)][SCORE_HIGHSCORE_KEY]
    return 0


def get_from_highscore_endless(data: dict, level: int) -> int:
    if str(level) in data:
        if ENDLESS_HIGHSCORE_KEY in data[str(level)]:
            return data[str(level)][ENDLESS_HIGHSCORE_KEY]
    return 0


def get_from_highscore(data: dict, level: int, endless: bool):
    if endless:
        return get_from_highscore_endless(data, level)
    return get_from_highscore_normal(data, level)


def write_score_if_highscore(score: int, level: int) -> bool:
    highscore_data = load_highscores()
    current_highscore = get_from_highscore_normal(highscore_data, level)
    if score < current_highscore or current_highscore == 0:
        if level in highscore_data:
            highscore_data[str(level)][SCORE_HIGHSCORE_KEY] = score
        else:
            highscore_data[str(level)] = {SCORE_HIGHSCORE_KEY: score}
        write_highscore(highscore_data)
        return True
    return False


def write_time_score_if_highscore(time: int, level: int, endless: bool):
    if not endless:
        return False
    highscore_data = load_highscores()
    current_highscore = get_from_highscore_endless(highscore_data, level)
    if time > current_highscore:
        if level in highscore_data:
            highscore_data[str(level)][ENDLESS_HIGHSCORE_KEY] = time
        else:
            highscore_data[str(level)] = {ENDLESS_HIGHSCORE_KEY: time}
        write_highscore(highscore_data)
        return True
    return False


def cell_rect(
    gx: int, gy: int, cell_w: float, cell_h: float, overlap: int = 0
) -> pg.Rect:
    left = int(round(gx * cell_w))
    top = int(round(gy * cell_h))
    right = int(round((gx + 1) * cell_w)) + overlap
    bottom = int(round((gy + 1) * cell_h)) + overlap
    return pg.Rect(left, top, max(1, right - left), max(1, bottom - top))
