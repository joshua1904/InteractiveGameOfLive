import pygame

WIDTH = 5 * 16
HEIGHT = 5 * 10


BACKGROUND_COLOR = "#0E131F"
SNAKE_COLOR = "#3B82F6"
PROJECTILE_COLOR = "#E879F9"
COLORS = [
    "#00F5D4",  # Neon Cyan / Mint
    "#FF2A85",  # Hot Magenta / Pink
    "#9B5DE5",  # Electric Violet
    "#00BBF9",  # Bright Sky Blue
    "#FEE440",  # Laser Yellow (sparsam als Akzent)
]
GRID_COLOR = "#161E31"
MAX_AGE_FOR_COLOR = 5

CELL_COLORS_BY_AGE = {
    0: "#A5F3FC",  # Frisch geboren: sehr helles Cyan
    1: "#22D3EE",  # Jung: leuchtendes Cyan
    2: "#06B6D4",  # Aktiv: kräftiges Türkis
    3: "#0891B2",  # Etwas älter: dunkleres Türkis
    4: "#0E7490",  # Alt: tiefes Blaugrün
    5: "#155E75",
    "default": "#164E63",
    "coming_soon": "#FFFFFF",
}
pygame.font.init()
BASE_FONT = pygame.font.SysFont(None, 50)
HUD_TEXT_COLOR = "#BAE6FD"


END_SCENE_INSTRUCTION = "PRESS SPACE TO RESTART OR BACKSPACE TO RETURN TO MENU"
COMMAND_ALPHABET = ":wq"
FRAMERATE = 24
