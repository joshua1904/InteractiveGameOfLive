# Example file showing a basic pg "game loop"
import random

import pygame as pg

from src.scenes.menu_scene import MenuScene

## pg setup

pg.init()

screen = pg.display.set_mode((0, 0), pg.FULLSCREEN)
#screen = pg.display.set_mode((1280, 720))

clock = pg.time.Clock()



current_scene = MenuScene(screen)
while True:
    events = pg.event.get()# flip() the display to put your work on screen
    # Check pygame.QUIT here...pg.display.flip()
    current_scene.handle_events(events)
    current_scene = current_scene.update()
    if not current_scene:
        break
    current_scene.draw()
    pg.display.flip()
    clock.tick(24)  # limits FPS to 60

