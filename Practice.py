import pygame
import random

# Initialize
pygame.init()

# Create the screen resolution
screen = pygame.display.set_mode((600,400))

# Variable for our game loop to run
done = False

# Importing an image (EGG)
egg = pygame.image.load("Yoshi_Egg").convert_alpha()
egg_rect = egg.get_rect()
egg_rect.x = 0
egg_rect.y = 0

# Ignore the background/invisible pixels
egg_mask = pygame.mask.from_surface(egg)

# Importing an image (YOSHI)
yoshi = pygame.image.load("yoshi").convert_alpha()
yoshi_rect = egg.get_rect()
yoshi_rect.x = 50
yoshi_rect.y = 50

# Ignore the background/invisible pixels
yoshi_mask = pygame.mask.from_surface(yoshi)

# Helps set up out update function, get the time for fps
clock - pygame.time.Clock()

# Game Loop
while not done:
    # Setting up the quit event
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    screen.fill((255,255,255))

# Drawing things

# Drawing red circle
# (Where, (color), (x, y), radius)
pygame.draw.circle(screen, (255,0,0), (30,30), 25)


screen.blit(egg, (egg_rect.x, egg_rect.y))
screen.blit(yoshi, (yoshi_rect.x, yoshi_rect.y))


# Logic
pressed = pygame.key.get_pressed()
if pressed[pygame.K_UP]:
    egg_rect.y -= 5
if pressed[pygame.K_DOWN]:
    egg_rect.y += 5
if pressed[pygame.K_LEFT]:
    egg_rect.x -= 5
if pressed[pygame.K_RIGHT]:
    egg_rect.x += 5

# Check collision between two images
if egg_rect.colliderect(yoshi_rect):
    offset = (yoshi_rect.x - egg_rect.x, yoshi_rect.y - egg_rect.y)
    if egg_mask.overlap(yoshi_mask, offset):
        yoshi_rect.x = random.randint(1,400)
        yoshi_rect.y = random.randint()

# Update the screen
pygame.display.flip()

# Update the FPS. 
clock.tick(60)