import pygame
import random

pygame.init()

SPRITE_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOR_CHANGE_EVENT = pygame.USEREVENT + 2

#BG Colors
RED = pygame.Color('red')
MAROON = pygame.Color('maroon')
ORANGE = pygame.Color('orange')
YELLOW = pygame.Color('yellow')
GREEN = pygame.Color('green')
BLUE = pygame.Color('blue')
INDIGO = pygame.Color('indigo')
TURQUOISE = pygame.Color('turquoise')
PURPLE = pygame.Color('purple')
MAGENTA = pygame.Color('magenta')
PINK = pygame.Color('pink')
WHITE = pygame.Color('white')

#Ball Colors
YELLOW = pygame.Color('yellow')
RED = pygame.Color('red')
ORANGE = pygame.Color('orange')
GREEN = pygame.Color('green')
BLUE = pygame.Color('blue')
BLACK = pygame.Color('black')
INDIGO = pygame.Color('indigo')
MAGENTA = pygame.Color('magenta')
PURPLE = pygame.Color('purple')
PINK = pygame.Color('pink')

# Ball class
class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, height, width, velocity):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1, 1]), random.choice([-1, 1])]

    def update(self):
        self.rect.move_ip(self.velocity)
        boundary_hit = False
        if self.rect.left <= 0 or self.rect.right >=500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True
        if self.rect.top <= 0 or self.rect.bottom >= 500:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True
        if boundary_hit:
            pygame.event.post(pygame.event.Event(SPRITE_COLOR_CHANGE_EVENT))
            pygame.event.post(pygame.event.Event(BACKGROUND_COLOR_CHANGE_EVENT))
    
    def chamge_color(self, color):
        self.image.fill(random.choice(color))

    def change_background_color(self, color):
        global background_color
        background_color = random.choice(color)

all_sprites_list = pygame.sprite.Group()

spl = Sprite(WHITE, 50, 50, [1, 1])
spl.rect.x = random.randint(0, 450)
spl.rect.y = random.randint(0, 450)

all_sprites_list.add(spl)

screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Bouncing Balls")
background_color = WHITE
screen.fill(background_color)

exit = False
clock = pygame.time.Clock()

while not exit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True
        elif event.type == SPRITE_COLOR_CHANGE_EVENT:
            spl.chamge_color([RED, ORANGE, YELLOW, GREEN, BLUE, INDIGO, PURPLE, MAGENTA, PINK])
        elif event.type == BACKGROUND_COLOR_CHANGE_EVENT:
            spl.change_background_color([RED, MAROON, ORANGE, YELLOW, GREEN, BLUE, INDIGO, TURQUOISE, PURPLE, MAGENTA, PINK])
    
    all_sprites_list.update()
    screen.fill(background_color)
    all_sprites_list.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

    