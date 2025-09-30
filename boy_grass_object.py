from pico2d import *
import random


# Game object class here
class Grass:
    def __init__(self):
        self.image = load_image('grass.png')
    pass

    def draw(self):
        self.image.draw(400, 30)
        pass

    def update(self):
        pass


class Boy:
    def __init__(self):
        self.x = 400
        self.image = load_image('run_animation.png')
        self.frame = 0

    pass

    def draw(self):
        self.image.clip_draw(self.frame * 100, 0, 100, 100, self.x, 90)
        pass

    def update(self):
        self.x += 5
        self.frame = (self.frame + 1) % 8
        pass


def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False

def reset_world():
    global running
    running = True
    global grass
    global boy
    boy = Boy()
    grass = Grass() # Grass 도장을 이용해서 grass 객체 생성
    pass

def update_world():
    grass.update()
    boy.update()
    pass

def render_world():
    clear_canvas()
    grass.draw()
    boy.draw()
    update_canvas()
    pass

open_canvas()

reset_world()
while running:
    handle_events()
    # 게임 로직
    update_world()
    # 렌더링
    render_world()
    delay(0.05)

close_canvas()
