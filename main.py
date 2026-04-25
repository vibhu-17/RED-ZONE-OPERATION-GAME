import pygame as pg
import sys
from settings import *
from map import *
from player import *
from raycasting import *
from object_renderer import *
from sprite_object import *
from object_handler import *
from weapon import *
from sound import *
from pathfinding import *

# ================= MENU FUNCTION =================
def show_menu():
    import os
    import pygame as pg
    import sys

    pg.init()
    screen = pg.display.set_mode((0, 0), pg.FULLSCREEN)
    pg.display.set_caption("RED ZONE OPERATION")

    width, height = screen.get_size()

    font = pg.font.SysFont("Arial", 60)
    title_font = pg.font.SysFont("Arial", 100, bold=True)

    # Background
    bg_path = os.path.join('resources', 'textures', 'menu_bg.png')
    bg = pg.image.load(bg_path)
    bg = pg.transform.scale(bg, (width, height))


    while True:
        screen.blit(bg, (0, 0))
        mouse_pos = pg.mouse.get_pos()

        #  TITLE
        title_text = title_font.render("RED ZONE OPERATION", True, (255, 0, 0))
        title_rect = title_text.get_rect(center=(width // 2, height // 4))
        screen.blit(title_text, title_rect)

        # Default colors & scale
        start_color = (255, 255, 255)
        quit_color = (255, 255, 255)
        start_scale = 1
        quit_scale = 1

        # Base text
        start_text = font.render("START", True, start_color)
        quit_text = font.render("QUIT", True, quit_color)

        start_rect = start_text.get_rect(center=(width // 2, height // 2))
        quit_rect = quit_text.get_rect(center=(width // 2, height // 2 + 100))

        #  HOVER EFFECT + SCALE
        hovered = None

        if start_rect.collidepoint(mouse_pos):
            start_color = (255, 215, 0)  # gold glow
            start_scale = 1.2
            hovered = "start"

        if quit_rect.collidepoint(mouse_pos):
            quit_color = (255, 50, 50)  # red glow
            quit_scale = 1.2
            hovered = "quit"

        # Re-render with effects
        start_text = font.render("START", True, start_color)
        quit_text = font.render("QUIT", True, quit_color)

        # Scale effect
        start_text = pg.transform.scale(
            start_text,
            (int(start_text.get_width() * start_scale),
             int(start_text.get_height() * start_scale))
        )

        quit_text = pg.transform.scale(
            quit_text,
            (int(quit_text.get_width() * quit_scale),
             int(quit_text.get_height() * quit_scale))
        )

        # Update rects after scaling
        start_rect = start_text.get_rect(center=(width // 2, height // 2))
        quit_rect = quit_text.get_rect(center=(width // 2, height // 2 + 100))

        # Draw
        screen.blit(start_text, start_rect)
        screen.blit(quit_text, quit_rect)

        # Events
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()

            if event.type == pg.MOUSEBUTTONDOWN:
                if start_rect.collidepoint(event.pos):
                    return
                if quit_rect.collidepoint(event.pos):
                    pg.quit()
                    sys.exit()

        pg.display.flip()
# ================= GAME CLASS =================
class Game:
    def __init__(self):
        pg.init()
        pg.mouse.set_visible(False)
        self.screen = pg.display.set_mode((0, 0), pg.FULLSCREEN)
        self.clock = pg.time.Clock()
        self.delta_time = 1
        self.global_trigger = False
        self.global_event = pg.USEREVENT + 0
        pg.time.set_timer(self.global_event, 40)
        self.new_game()

    def new_game(self):
        self.map = Map(self)
        self.player = Player(self)
        self.object_renderer = ObjectRenderer(self)
        self.raycasting = RayCasting(self)
        self.object_handler = ObjectHandler(self)
        self.weapon = Weapon(self)
        self.sound = Sound(self)
        self.pathfinding = PathFinding(self)
        pg.mixer.music.play(-1)

    def update(self):
        self.player.update()
        self.raycasting.update()
        self.object_handler.update()
        self.weapon.update()
        pg.display.flip()
        self.delta_time = self.clock.tick(FPS)
        pg.display.set_caption(f'{self.clock.get_fps() :.1f}')

    def draw(self):
        self.object_renderer.draw()
        self.weapon.draw()

    def check_events(self):
        self.global_trigger = False
        for event in pg.event.get():
            if event.type == pg.QUIT or (event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE):
                pg.quit()
                sys.exit()
            elif event.type == self.global_event:
                self.global_trigger = True
            self.player.single_fire_event(event)

    def run(self):
        while True:
            self.check_events()
            self.update()
            self.draw()


# ================= ENTRY POINT =================
if __name__ == '__main__':
    show_menu()      # 🔥 MENU FIRST
    game = Game()    # then game starts
    game.run()
