import pygame ,os
from character import Character
from camera import Camera
import word

world_size = [3000, 2000]
screen_size = [800, 600]

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((screen_size[0], screen_size[1]))
pygame.display.set_caption("Simple Pygame")
clock = pygame.time.Clock()
assets_dir = os.path.join(os.path.dirname(__file__), 'assets')


map_img = None
map_path = os.path.join(assets_dir, 'mapa.png')
if(os.path.exists(map_path)):
    map_img = pygame.image.load(map_path).convert()
    world_size = map_img.get_size()


player =  Character(world_size[0] / 2, world_size[1] / 2, assets_dir, speed=200, word_size=world_size)
camera = Camera(screen_size,world_size,deadzone_frac=0.7, smoothing=5.0)

# Main game loop
running = True
while running:
    dt = clock.tick(60) / 1000.0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    player.handle_input(keys)
    player.update(dt)

    #aktualizacja kamery 
    camera.update((player.x, player.y), dt)


    #screen.fill((255, 255, 255))
    if(map_img):
        mx, my = camera.apply((0,0))
        screen.blit(map_img, (mx, my))
       # print("mapa")
    else:
        screen.fill((255, 255, 255))
        

    screen.blit(player.image, camera.apply_rect(player.rect))

    #player.draw(screen)
    pygame.display.flip()

pygame.quit() 