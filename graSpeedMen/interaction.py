import pygame

class CollisionResolver:
    """
    Rozwiązuje kolizje osiowo (X, potem Y).
    Oczekuje, że MapLayer.blocks to lista obiektów z .rect i .passable.
    player powinien mieć pola: x, y, image, rect.
    """
    def __init__(self, map_layer):
        self.map_layer = map_layer
    def resolve(self, player, prev_pos):
        prev_x, prev_y = prev_pos
        

        