import random

from pico2d import *

class ball:
    def __init__(self):
        self.x = random.random(100, 700)
        self.y = 599
        if random.random()%2==0:
            self.image = load_image('ball21x21.png')
        else:
            self.image = load_image('ball41x41.png')
    def draw(self):
        pass

    def update(self):
        self.x -=5
        pass

class boy:
    def __init__(self):
        pass
    def draw(self):
        pass
    def update(self):
        pass

def handle_events():
    global running
    evnts = get_events()
    for event in evnts:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False

def reset_world():
    pass

def update_world():
    pass

def render_world():
    clear_canvas()
    update_canvas()
    pass


running = True
open_canvas()
reset_world
while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)


close_canvas()