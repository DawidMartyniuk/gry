import os
import pygame


class Block:
    def __init__(self, rect: pygame.Rect, btype: str = 'dirt', passable: bool = False):
        self.rect = rect
        self.type = btype
        self.passable = passable


class MapLayer:
    def __init__(self, assets_dir, map_filename, block_dirt, block_dirt_height = None, block_dirt_count=None, world_size=None):
        self.assets_dir = assets_dir
        # load map
        map_path = os.path.join(assets_dir, map_filename)
        self.map_img = pygame.image.load(map_path).convert() if os.path.exists(map_path) else None

        # world size
        if world_size is not None:
            self.world_w, self.world_h = int(world_size[0]), int(world_size[1])
        elif self.map_img:
            self.world_w, self.world_h = self.map_img.get_size()
        else:
            self.world_w, self.world_h = 3000, 2000

        # load dirt tile
        dirt_path = os.path.join(assets_dir, block_dirt)
        self.dirt = pygame.image.load(dirt_path).convert_alpha() if os.path.exists(dirt_path) else None

        # generate blocks along bottom edge (store Block objects)
        self.blocks = []
        if self.dirt:
            dirt_w, dirt_h = self.dirt.get_size()
            if block_dirt_count is None:
                count_dirt = (self.world_w + dirt_w - 1) // dirt_w
            else:
                count_dirt = max(1, int(block_dirt_count))

            height = max(1, int(block_dirt_height)) if block_dirt_height is not None else 1
            for j in range(height):
                for i in range(count_dirt):
                    r = self.dirt.get_rect()
                    r.x = i * dirt_w
                    # stack rows from the bottom upward
                    r.bottom = self.world_h - j * dirt_h
                    self.blocks.append(Block(r, btype='dirt', passable=False))

    def draw(self, surface, camera):
        # draw map background
        if self.map_img:
            mx, my = camera.apply((0, 0))
            surface.blit(self.map_img, (int(mx), int(my)))
        else:
            surface.fill((255, 255, 255))

        # draw dirt blocks
        if self.dirt:
            for b in self.blocks:
                screen_rect = camera.apply_rect(b.rect)
                surface.blit(self.dirt, screen_rect.topleft)

    def get_block_in_rect(self, rect_world: pygame.Rect):
        # return list of Block objects colliding with rect_world
        res = []
        for b in self.blocks:
            if rect_world.colliderect(b.rect):
                res.append(b)
        return res

    def get_block_world_rect(self, index):
        return self.blocks[index].rect if 0 <= index < len(self.blocks) else None
