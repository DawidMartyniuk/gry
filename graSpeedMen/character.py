import pygame, os, math
class Character:
    def __init__(self, x, y, assets_dir, speed):
        self.x, self.y = x, y
        self.speed = speed
        self.direction = 'down'
        self.images = {'down': [], 'up': [], 'left': [], 'right': []}
        self.frame = 0
        self.frame_timer = 0.000
        self.frame_duration = 0.15
        self.vx = self.vy = 0
        self.load_images(assets_dir)
        if not self.images[self.direction]:
            surf = pygame.Surface((32, 32), pygame.SRCALPHA)
            surf.fill((255, 0, 255))
            self.images[self.direction] = [surf]



        self.image = self.images[self.direction][self.frame] # inicialize direction
        self.rect = self.image.get_rect(center=(self.x, self.y))
       
    def load_images(self, d):
        for dir_name in ('down', 'left', 'right' , 'up'):
            i = 1
            while True:
                path = os.path.join(d, f"boy_{dir_name}_{i}.png")
                if not os.path.exists(path):
                    break
                img = pygame.image.load(path).convert_alpha()
                self.images[dir_name].append(img)
                i += 1
    def handle_input(self, keys):
        dx = dy = 0
        if keys[pygame.K_UP]: dy = -1; self.direction = 'up'
        if keys[pygame.K_DOWN]: dy = 1; self.direction = 'down'
        if keys[pygame.K_LEFT]: dx = -1; self.direction = 'left'
        if keys[pygame.K_RIGHT]: dx = 1; self.direction = 'right'
        self.vx, self.vy = dx , dy 
    def update(self, dt):
        if(getattr(self,'vx', 0) or getattr(self,'vy', 0)):
           self.x += self.vx * self.speed * dt
           self.y += self.vy * self.speed * dt
           self.frame_timer += dt
           if self.frame_timer >= self.frame_duration:
                self.frame_timer -= self.frame_duration
                self.frame = (self.frame + 1) % len(self.images[self.direction])
        else:
            self.frame = 0
        self.image = self.images[self.direction][self.frame]
        self.rect = self.image.get_rect(center=(self.x,self.y))

    def draw(self, surface):
        surface.blit(self.image, self.rect)