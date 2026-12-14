import pygame as pg


class Scene:
    def __init__(self, screen):
        self.screen_width, self.screen_height = screen.get_size()
        self.screen = screen
        if not pg.mixer.get_init():
            pg.mixer.init()

    def handle_events(self, events):
        pass

    def update(self):
        pass

    def draw(self):
        pass
