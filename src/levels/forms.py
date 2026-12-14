# Period 2: alternates between horizontal and vertical bars
from utils import Point

blinker = [
    Point(0, 1),
    Point(1, 1),
    Point(2, 1),
]

# Period 2: two offset rows that shift back and forth
toad = [
    Point(1, 1),
    Point(2, 1),
    Point(3, 1),
    Point(0, 2),
    Point(1, 2),
    Point(2, 2),
]

# Period 3: large symmetric star-like oscillator (48 cells)
pulsar = [
    # Top & bottom outer horizontal bars
    Point(2, 1),
    Point(3, 1),
    Point(4, 1),
    Point(8, 1),
    Point(9, 1),
    Point(10, 1),
    Point(2, 11),
    Point(3, 11),
    Point(4, 11),
    Point(8, 11),
    Point(9, 11),
    Point(10, 11),
    # Top & bottom inner horizontal bars
    Point(2, 4),
    Point(3, 4),
    Point(4, 4),
    Point(8, 4),
    Point(9, 4),
    Point(10, 4),
    Point(2, 8),
    Point(3, 8),
    Point(4, 8),
    Point(8, 8),
    Point(9, 8),
    Point(10, 8),
    # Left & right outer vertical bars
    Point(1, 2),
    Point(1, 3),
    Point(1, 4),
    Point(1, 8),
    Point(1, 9),
    Point(1, 10),
    Point(11, 2),
    Point(11, 3),
    Point(11, 4),
    Point(11, 8),
    Point(11, 9),
    Point(11, 10),
    # Left & right inner vertical bars
    Point(4, 2),
    Point(4, 3),
    Point(4, 4),
    Point(4, 8),
    Point(4, 9),
    Point(4, 10),
    Point(8, 2),
    Point(8, 3),
    Point(8, 4),
    Point(8, 8),
    Point(8, 9),
    Point(8, 10),
]
# Gosper Glider Gun (period 30, 36 cells): emits a new glider every 30 steps
gosper_glider_gun = [
    # Left block
    Point(0, 4),
    Point(1, 4),
    Point(0, 5),
    Point(1, 5),
    # Left emitter
    Point(10, 4),
    Point(10, 5),
    Point(10, 6),
    Point(11, 3),
    Point(11, 7),
    Point(12, 2),
    Point(12, 8),
    Point(13, 2),
    Point(13, 8),
    Point(14, 5),
    Point(15, 3),
    Point(15, 7),
    Point(16, 4),
    Point(16, 5),
    Point(16, 6),
    Point(17, 5),
    # Right emitter
    Point(20, 2),
    Point(20, 3),
    Point(20, 4),
    Point(21, 2),
    Point(21, 3),
    Point(21, 4),
    Point(22, 1),
    Point(22, 5),
    Point(24, 0),
    Point(24, 1),
    Point(24, 5),
    Point(24, 6),
    # Right block
    Point(34, 2),
    Point(35, 2),
    Point(34, 3),
    Point(35, 3),
]
# 5 cells: evolves for ~1,103 generations before stabilizing
r_pentomino = [
    Point(1, 0),
    Point(2, 0),
    Point(0, 1),
    Point(1, 1),
    Point(1, 2),
]

# 7 cells: takes 5,206 generations to stabilize and leaves gliders behind
acorn = [
    Point(1, 0),
    Point(3, 1),
    Point(0, 2),
    Point(1, 2),
    Point(4, 2),
    Point(5, 2),
    Point(6, 2),
]
forms = [acorn, r_pentomino, blinker, gosper_glider_gun, pulsar, toad]
