import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sprite Color Change Example")

# Colors
WHITE = (255, 255, 255)
COLOR_LIST = [
    (255, 0, 0),     # Red
    (0, 255, 0),     # Green
    (0, 0, 255),     # Blue
    (255, 255, 0),   # Yellow
    (255, 105, 180), # Pink
    (255, 140, 0)    # Orange
]

# Define a custom event for color change
CHANGE_COLOR = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR, 1000)  # every 1000 ms = 1 second

# Sprite class
class ColorSprite(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((100, 100))
        self.color = random.choice(COLOR_LIST)
        self.image.fill(self.color)
        self.rect = self.image.get_rect(center=(x, y))

    def change_color(self):
        self.color = random.choice(COLOR_LIST)
        self.image.fill(self.color)

# Create sprite group and add sprites
all_sprites = pygame.sprite.Group()

for i in range(3):  # 3 sprites
    sprite = ColorSprite(200 + i * 200, HEIGHT // 2)
    all_sprites.add(sprite)

# Main loop
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Custom event: change color
        if event.type == CHANGE_COLOR:
            for sprite in all_sprites:
                sprite.change_color()

    # Fill background
    screen.fill(WHITE)

    # Draw all sprites
    all_sprites.draw(screen)

    # Update screen
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
