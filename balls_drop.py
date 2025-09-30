from pico2d import *


def handle_events():
    pass

def update_world():
    pass

def render_world():
    pass


running = True
open_canvas()
while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)


close_canvas()