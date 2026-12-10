class Scene:
    def __init__(self, screen):
        self.screen_width, self.screen_height = screen.get_size()
        self.screen = screen
    def handle_events(self, events): pass
    def update(self): pass
    def draw(self): pass