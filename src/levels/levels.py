from src.utils import Point

WIDTH = 5 * 16  # 80
HEIGHT = 5 * 10  # 50


def shift(points, dx, dy):
    """Verschiebt eine Liste von Points um (dx, dy) innerhalb des Spielfelds."""
    return [Point(p.x + dx, p.y + dy) for p in points]


# Level 1: Einstieg mit Blinkern und einem statischen Block
level1 = [
    # Horizontaler Blinker (links-mitte)
    Point(20, 25),
    Point(21, 25),
    Point(22, 25),
    # Vertikaler Blinker (mitte)
    Point(40, 23),
    Point(40, 24),
    Point(40, 25),
    # Kleiner Block (rechts-mitte)
    Point(58, 24),
    Point(59, 24),
    Point(58, 25),
    Point(59, 25),
]


# Level 2: Zwei Glider auf Kollisions-/Reaktionskurs in der Mitte
glider_a = [
    Point(15, 12),
    Point(16, 13),
    Point(14, 14),
    Point(15, 14),
    Point(16, 14),
]

glider_b = [
    Point(55, 12),
    Point(54, 13),
    Point(54, 14),
    Point(55, 14),
    Point(56, 14),
]

level2 = (
    glider_a
    + glider_b
    + [
        # Kleiner Störer im Zentrum
        Point(36, 20),
        Point(37, 20),
        Point(38, 20),
    ]
)


# Level 3: Dichte Cluster – zusätzliche Zellen erzeugen Überbevölkerung (> 3 Nachbarn)
level3 = [
    # Linker dichter Cluster
    Point(24, 22),
    Point(25, 22),
    Point(26, 22),
    Point(24, 23),
    Point(25, 23),
    Point(26, 23),
    Point(25, 24),
    # Rechter dichter Cluster
    Point(52, 22),
    Point(53, 22),
    Point(54, 22),
    Point(52, 23),
    Point(53, 23),
    Point(54, 23),
    Point(53, 24),
]


# Level 4: Mehrere Oszillatoren (Blinker & Beacon) verteilt auf dem 80x50 Feld
beacon = [
    Point(38, 14),
    Point(39, 14),
    Point(38, 15),
    Point(41, 16),
    Point(40, 17),
    Point(41, 17),
]

level4 = beacon + [
    # Oben links
    Point(14, 12),
    Point(15, 12),
    Point(16, 12),
    # Unten links
    Point(18, 36),
    Point(18, 37),
    Point(18, 38),
    # Unten rechts
    Point(60, 35),
    Point(61, 35),
    Point(62, 35),
]


# Level 5: Gosper Glider Gun (leicht nach links versetzt für mehr Flugweg)
offset_x = 14
offset_y = (HEIGHT - 9) // 2  # 20

gosper_gun_raw = [
    Point(1, 5),
    Point(1, 6),
    Point(2, 5),
    Point(2, 6),
    Point(11, 5),
    Point(11, 6),
    Point(11, 7),
    Point(12, 4),
    Point(12, 8),
    Point(13, 3),
    Point(13, 9),
    Point(14, 3),
    Point(14, 9),
    Point(15, 6),
    Point(16, 4),
    Point(16, 8),
    Point(17, 5),
    Point(17, 6),
    Point(17, 7),
    Point(18, 6),
    Point(21, 3),
    Point(21, 4),
    Point(21, 5),
    Point(22, 3),
    Point(22, 4),
    Point(22, 5),
    Point(23, 2),
    Point(23, 6),
    Point(25, 1),
    Point(25, 2),
    Point(25, 6),
    Point(25, 7),
    Point(35, 3),
    Point(35, 4),
    Point(36, 3),
    Point(36, 4),
]

level5 = shift(gosper_gun_raw, offset_x, offset_y)


levels = [level1, level2, level3, level4, level5]
