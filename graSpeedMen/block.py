import os
import pygame

class Block:
    def __init__(self, rect: pygame.Rect, btype: str = 'dirt', passable: bool = False):
        self.rect = rect
        self.type = type
        self.passable = passable