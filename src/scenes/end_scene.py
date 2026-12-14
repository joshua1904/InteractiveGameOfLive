import pygame as pg

from settings import FRAMERATE
from src.scenes.menu_scene import MenuScene
from src.scenes.scene import Scene
from src.settings import BASE_FONT, END_SCENE_INSTRUCTION
from src.utils import write_score_if_highscore, write_time_score_if_highscore


class EndScene(Scene):

    def __init__(
        self, screen, level: int, won: int, score: int, time: int, endless: bool = False
    ):
        super().__init__(screen)
        self.screen = screen
        self.level = level
        self.won = won
        self.selected_level = 0
        # Built-in default font (works right away with no font file needed)
        self.start_game = False
        self.go_to_menu = False
        self.tick = 0
        self.end_text = BASE_FONT.render(END_SCENE_INSTRUCTION, True, "red")
        self.endless = endless
        if not won:
            write_time_score_if_highscore(time, level, endless)
            self.sound = pg.mixer.Sound("src/files/sounds/game_over.mp3")
            bg_raw = pg.image.load("src/files/pictures/game_over.png").convert()
            self.background = pg.transform.smoothscale(
                bg_raw, (self.screen_width, self.screen_height)
            )
        else:
            write_score_if_highscore(score, level)
            self.sound = pg.mixer.Sound("src/files/sounds/game_won.mp3")
            bg_raw = pg.image.load("src/files/pictures/win.png").convert()
            self.background = pg.transform.smoothscale(
                bg_raw, (self.screen_width, self.screen_height)
            )
        self.sound.play()
        self.end_text_rect = self.end_text.get_rect(
            centerx=self.screen_width // 2, top=self.screen_height - 50
        )

    def handle_events(self, events):
        for event in events:
            if event.type == pg.KEYDOWN and event.key == pg.K_BACKSPACE:
                self.go_to_menu = True
            if event.type == pg.KEYDOWN and event.key == pg.K_SPACE:
                self.start_game = True

    def update(self):
        if self.tick < FRAMERATE:
            self.tick += 1
        else:
            self.tick = 0
        if self.start_game:
            from src.scenes.game_scene import GameScene

            self.sound.stop()
            return GameScene(self.screen, self.level, self.endless)
        elif self.go_to_menu:
            self.sound.stop()
            return MenuScene(self.screen)
        return self

    def draw(self):
        self.screen.fill((25, 25, 45))
        self.screen.blit(self.background, (0, 0))
        if self.tick > FRAMERATE / 2:
            self.screen.blit(self.end_text, self.end_text_rect)
