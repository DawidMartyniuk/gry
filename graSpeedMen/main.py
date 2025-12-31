import pygame ,os
from graSpeedMen.character import Character

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("Simple Pygame")
clock = pygame.time.Clock()
assets_dir = os.path.join(os.path.dirname(__file__), 'assets')


player =  Character(400, 300, assets_dir, speed=100)

# Main game loop
running = True
while running:
    dt = clock.tick(60) / 1000  # Delta time in seconds.
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    player.handle_input(keys)
    player.update(dt)

    
    
    screen.fill((255, 255, 255))
    player.draw(screen)
    pygame.display.flip()

pygame.quit()