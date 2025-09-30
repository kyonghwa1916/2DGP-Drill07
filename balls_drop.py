import random

from pico2d import *

class Grass:
    def __init__(self):
        self.image = load_image('grass.png')
    pass

    def draw(self):
        self.image.draw(400, 30)
        pass

    def update(self):
        pass

class ball:
    def __init__(self):
        self.x = random.randint(100, 700)
        self.y = 599
        image = random.choice(['ball21x21.png', 'ball41x41.png'])
        self.image = load_image(image)
        self.speed = random.randint(5, 20)
    def draw(self):
        self.image.draw(self.x, self.y)
        pass

    def update(self):

        if self.y > 65:
            self.y -= self.speed
        pass

class Boy:
    def __init__(self):
        self.x = 100
        self.y = 90
        self.image = load_image('run_animation.png')
        self.frame = 0
    def draw(self):
        self.image.clip_draw(self.frame * 100, 0, 100, 100, self.x, 90)
        pass
    def update(self):
        if self.x <780:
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
    global world
    world = []
    grass = Grass()
    world.append(grass)
    balls = [ball() for _ in range(20)]
    world.extend(balls)
    boy = Boy()
    world.append(boy)




def update_world():
    for game_object in world:
        game_object.update()

def render_world():
    clear_canvas()
    for game_object in world:
        game_object.draw()
    update_canvas()
    pass


open_canvas()
reset_world()
while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)


close_canvas()