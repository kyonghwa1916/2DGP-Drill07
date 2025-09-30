from pico2d import *

open_canvas()

while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)


close_canvas()