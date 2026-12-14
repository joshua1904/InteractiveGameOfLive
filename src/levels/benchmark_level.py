from src.utils import Point

WIDTH = 5 * 16  # 80
HEIGHT = 5 * 10  # 50


def shift(points, dx, dy):
    return [Point(p.x + dx, p.y + dy) for p in points]


def make_pulsar(cx, cy):
    quadrant = [
        Point(-6, -4),
        Point(-5, -4),
        Point(-4, -4),
        Point(-1, -6),
        Point(-1, -5),
        Point(-1, -4),
        Point(-6, -1),
        Point(-5, -1),
        Point(-4, -1),
    ]
    raw = (
        quadrant
        + [Point(-p.x, p.y) for p in quadrant]
        + [Point(p.x, -p.y) for p in quadrant]
        + [Point(-p.x, -p.y) for p in quadrant]
    )
    return [
        Point(cx + x, cy + y)
        for (x, y) in {(p.x, p.y) for p in raw}
        if 0 <= cx + x < WIDTH and 0 <= cy + y < HEIGHT
    ]


def make_glider_down_right(x, y):
    return [
        Point(x + 1, y),
        Point(x + 2, y + 1),
        Point(x, y + 2),
        Point(x + 1, y + 2),
        Point(x + 2, y + 2),
    ]


def make_glider_down_left(x, y):
    return [
        Point(x + 1, y),
        Point(x, y + 1),
        Point(x, y + 2),
        Point(x + 1, y + 2),
        Point(x + 2, y + 2),
    ]


# 1. Zwei Pulsare (je ~48 Zellen, starkes Flackern)
pulsar_left = make_pulsar(20, 25)
pulsar_right = make_pulsar(60, 25)

# 2. R-Pentomino-Keim (chaotisches Wachstum)
r_pentomino = [
    Point(40, 12),
    Point(41, 12),
    Point(39, 13),
    Point(40, 13),
    Point(40, 14),
]

# 3. Mehrere Glider-Wellen von oben und den Seiten
gliders = (
    make_glider_down_right(6, 4)
    + make_glider_down_right(14, 4)
    + make_glider_down_right(28, 4)
    + make_glider_down_left(50, 4)
    + make_glider_down_left(62, 4)
    + make_glider_down_left(70, 4)
)

# 4. Blinker- und Beacon-Felder für extra Bewegung
oscillators = [
    # Blinker-Reihe oben-mitte
    Point(36, 6),
    Point(37, 6),
    Point(38, 6),
    Point(42, 6),
    Point(43, 6),
    Point(44, 6),
    # Beacons unten
    Point(18, 40),
    Point(19, 40),
    Point(18, 41),
    Point(21, 42),
    Point(20, 43),
    Point(21, 43),
    Point(58, 40),
    Point(59, 40),
    Point(58, 41),
    Point(61, 42),
    Point(60, 43),
    Point(61, 43),
]

# 5. Dichte Cluster im unteren Zentrum für Überbevölkerungs- und Kettenreaktionen
dense_clusters = [
    Point(x, y)
    for ox, oy in [(34, 34), (43, 34)]
    for y in range(oy, oy + 5)
    for x in range(ox, ox + 5)
    if (x + y) % 2 == 0 or (x - ox in (1, 2, 3) and y - oy in (1, 2, 3))
]

# Deduplizieren und innerhalb der Spielfeldgrenzen halten
level_benchmark = [
    Point(p.x, p.y)
    for p in {
        (pt.x, pt.y): pt
        for pt in (
            pulsar_left
            + pulsar_right
            + r_pentomino
            + gliders
            + oscillators
            + dense_clusters
        )
        if 0 <= pt.x < WIDTH and 0 <= pt.y < HEIGHT
    }.values()
]
