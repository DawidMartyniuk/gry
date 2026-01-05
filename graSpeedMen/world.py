import os
import pygame

class MapLayer:
    def __init__(self, assets_dir, map_filename, block_dirt, block_dirt_height, block_dirt_count = None, world_size=None):
        self.assets_dir = assets_dir
        #load map
        map_path =os.path.join(assets_dir, map_filename)
        self.map_img = pygame.image.load(map_path).convert() if os.path.exists(map_path) else None

        #word size
        if world_size is not None:
            self.world_w, self.world_h = int(world_size[0]), int(world_size[1])
        elif self.map_img:
            self.world_w, self.world_h = self.map_img.get_size()
        else:
            self.world_w, self.world_h = 3000, 2000

        dirt_path = os.path.join(assets_dir, block_dirt)
        self.dirt = pygame.image.load(dirt_path).convert_alpha() if os.path.exists(dirt_path) else None
     
        
        #gemerate blocks along bottom edge
        self.blocks = []
        if self.dirt:
            dirt_w, dirt_h = self.dirt.get_size()
            if block_dirt_count is None:
                count_dirt =(self.world_w + dirt_w -1) // dirt_w
            else:
                count_dirt = max(1, int(block_dirt_count))

            #block_dirt_count = world_size[0] / dirt_w 
        
            #spacing = self.world_w /  (block_dirt_count + 1.0)
           
            height = max(1, int(block_dirt_height)) if block_dirt_height is not None else 1
            for j in range(height):
                for i in range(count_dirt):
                    rect = self.dirt.get_rect()
                    rect.x = i * dirt_w
                    # stack rows from the bottom upward
                    rect.bottom = self.world_h - j * dirt_h
                    self.blocks.append(rect)

    def draw(self, surface,camera):
           #rysowanie mapy
        if self.map_img:
            mx, my = camera.apply((0,0))
            surface.blit(self.map_img, (int(mx), int(my)))
        else:
            surface.fill((255, 255, 255))
            #rysowanie bloków 
        if self.dirt:
            for rect in self.blocks:
                # camera.apply przyjmuje (x,y) jako jedną krotkę
                screen_pos = camera.apply((rect.x, rect.y))
                surface.blit(self.dirt, (int(screen_pos[0]), int(screen_pos[1])))
    def get_block_in_rect(self,rect_world: pygame.Rect):
        res = []
        for b in self.blocks:
            if rect_world.colliderect(b.rect):
                res.append(b)
        return res
        
                    
    # def player_on_block(self, player_world_rect):
    # # player_world_rect: pygame.Rect in world coordinates
    #     for idx, brect in enumerate(self.blocks):
    #         if player_world_rect.colliderect(brect):
    #             return idx  # zwraca index bloku
    #     return None

    def get_block_world_rect(self, index):
        return list(self.blocks)[index] if 0 <= index < len(self.blocks) else None
