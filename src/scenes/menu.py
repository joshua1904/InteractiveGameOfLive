import pygame as pg


class MenuScene:

    def __init__(self, screen):
        self.screen = screen
        self.play_button = pg.Rect(350, 320, 140, 55)  # Adjust position/size as needed
        self.selected_level = 0
        # Built-in default font (works right away with no font file needed)
        self.title_font = pg.font.Font(None, 72)
        self.prompt_font = pg.font.Font(None, 32)
        self.start_game = False

    def handle_events(self, events):
        for event in events:
            if event.type == pg.KEYDOWN and event.key == pg.K_0:
                self.selected_level = 0
                self.start_game = True
            if event.type == pg.KEYDOWN and event.key == pg.K_1:
                self.selected_level = 1
                self.start_game = True
            if event.type == pg.KEYDOWN and event.key == pg.K_2:
                self.selected_level = 2
                self.start_game = True
            if event.type == pg.KEYDOWN and event.key == pg.K_3:
                self.selected_level = 3
                self.start_game = True
            if event.type == pg.KEYDOWN and event.key == pg.K_4:
                self.selected_level = 4
                self.start_game = True
            if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                if self.play_button.collidepoint(event.pos):
                    self.start_game = True # Switch to GameScene here or in update()

    def update(self):
        from src.scenes.game_scene import GameScene
        return GameScene(self.screen, self.selected_level) if self.start_game else self

    def draw(self):
        self.screen.fill((25, 25, 45))
        self.screen.blit(self.title_font.render("SNAKE", True, (255, 255, 255)), (310, 180))

        pg.draw.rect(self.screen, (60, 170, 90), self.play_button)
        self.screen.blit(self.prompt_font.render("PLAY", True, (255, 255, 255)), (368, 336))
        self.screen.blit(self.prompt_font.render("or press SPACE", True, (180, 180, 200)), (310, 410))