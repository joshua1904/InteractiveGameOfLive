from src.utils import Point


class Projectile:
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
