import pygame

class CollisionResolver:
    """
    Rozwiązuje kolizje osiowo (X, potem Y).
    Oczekuje, że MapLayer.blocks to lista Block (ma .rect i .passable).
    player powinien mieć pola: x, y, image, rect.
    """
    def __init__(self, map_layer):
        self.map_layer = map_layer

    def resolve(self, player, prev_pos):
        prev_x, prev_y = prev_pos

        # X axis
        rect_x = player.image.get_rect(center=(player.x, prev_y))
        colliders_x = self.map_layer.get_block_in_rect(rect_x)
        for b in colliders_x:
            if rect_x.colliderect(b.rect) and not getattr(b, "passable", False):
                if player.x > prev_x:
                    player.x = b.rect.left - rect_x.width / 2
                else:
                    player.x = b.rect.right + rect_x.width / 2
                rect_x = player.image.get_rect(center=(player.x, prev_y))

        # Y axis
        rect_y = player.image.get_rect(center=(player.x, player.y))
        colliders_y = self.map_layer.get_block_in_rect(rect_y)
        for b in colliders_y:
            if rect_y.colliderect(b.rect) and not getattr(b, "passable", False):
                if player.y > prev_y:
                    player.y = b.rect.top - rect_y.height / 2
                else:
                    player.y = b.rect.bottom + rect_y.height / 2
                rect_y = player.image.get_rect(center=(player.x, player.y))

        # final rect in world coords
        player.rect = player.image.get_rect(center=(player.x, player.y))

        return {
            "x_colliders": colliders_x,
            "y_colliders": colliders_y
        }
    def on_dirt(block, player):
        print("Player stepped on dirt block at", block.rect.topleft)
        pass
class InteractionManager:
    def __init__(self):
        # handlers: mapping type -> list of callables
        self.handlers = {}

    def register(self, block_type, handler):
        # dodaj handler do listy (nie nadpisuj)
        self.handlers.setdefault(block_type, []).append(handler)

    def dispatch(self, block_type, *args, **kwargs):
        # wywołaj wszystkie zarejestrowane handlery dla typu
        for h in self.handlers.get(block_type, []):
            h(*args, **kwargs)

    def handle_overlap(self, blocks, player):
        # blocks: iterable of Block objects
        for b in blocks:
            for h in self.handlers.get(getattr(b, "type", None), []):
                h(b, player)
    def on_dirt(self, block, player):
        print("Player stepped on dirt block at", block.rect.topleft)





