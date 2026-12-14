import pygame as pg

from src.levels.levels import levels
from src.scenes.scene import Scene
from src.settings import BACKGROUND_COLOR, BASE_FONT, COMMAND_ALPHABET
from src.utils import load_highscores, get_from_highscore_normal, get_from_highscore


class MenuScene(Scene):

    def __init__(self, screen):
        super().__init__(screen)
        self.screen = screen
        self.selected_level = 0
        self.start_game = False
        box_size = 500
        self.level_rect = pg.Rect(0, 0, box_size, box_size)
        self.level_rect.center = (self.screen_width // 2, self.screen_height // 2)
        self.level_font = pg.font.SysFont(None, 200)
        self.heading_font = pg.font.SysFont(None, 300)
        self.max_level = len(levels) - 1
        self.click_sound = pg.mixer.Sound("src/files/sounds/click.wav")
        self.highscore_data = load_highscores()
        self.command_mode = ""
        self.command = ""
        self.endless = False

    def handle_events(self, events):
        for event in events:
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_LEFT:
                    if self.selected_level != 0:
                        self.selected_level -= 1
                    else:
                        self.selected_level = self.max_level
                    self.click_sound.play()
                if event.key == pg.K_RIGHT:
                    if self.selected_level != self.max_level:
                        self.selected_level += 1
                    else:
                        self.selected_level = 0
                    self.click_sound.play()
                if event.key == pg.K_SPACE:
                    self.start_game = True
                    self.click_sound.play()
                if event.key == pg.K_TAB:
                    self.endless = not self.endless
                    self.click_sound.play()
                if event.key == pg.K_ESCAPE:
                    self.command_mode = True
                    self.command = ""
                if self.command_mode:
                    self.command += (
                        event.unicode if event.unicode in COMMAND_ALPHABET else ""
                    )

    def update(self):
        if self.command in (":q", ":wq"):
            return None
        from src.scenes.game_scene import GameScene

        return (
            GameScene(self.screen, self.selected_level, self.endless)
            if self.start_game
            else self
        )

    def draw(self):
        self.screen.fill(BACKGROUND_COLOR)
        pg.draw.rect(self.screen, "#155E75", self.level_rect, border_radius=50)
        pg.draw.rect(self.screen, "#22D3EE", self.level_rect, width=3, border_radius=50)

        top_padding = 18
        bottom_padding = 18

        heading = "SNAKE OF LIFE" if not self.endless else "SNAKE OF LIFE (ENDLESS)"
        heading_surf = self.heading_font.render(heading, True, "#155E75")
        heading_rect = heading_surf.get_rect(midtop=(self.screen.get_width() // 2, 50))
        self.screen.blit(heading_surf, heading_rect)

        # Text oben im Quadrat
        top_surf = BASE_FONT.render("LEVEL", True, "#BAE6FD")
        top_rect = top_surf.get_rect(
            midtop=(self.level_rect.centerx, self.level_rect.top + top_padding)
        )
        self.screen.blit(top_surf, top_rect)

        # Zahl in der Mitte des Quadrats
        text_surf = self.level_font.render(str(self.selected_level), True, "#F8FAFC")
        text_rect = text_surf.get_rect(center=self.level_rect.center)
        self.screen.blit(text_surf, text_rect)

        # Text unten im Quadrat
        bottom_surf = BASE_FONT.render(
            f"HIGHSCORE: {get_from_highscore(self.highscore_data, self.selected_level, self.endless)}",
            True,
            "#BAE6FD",
        )
        bottom_rect = bottom_surf.get_rect(
            midbottom=(self.level_rect.centerx, self.level_rect.bottom - bottom_padding)
        )
        self.screen.blit(bottom_surf, bottom_rect)
