from pathlib import Path

import pygame
from items import SPELLS


def make_sprites():
    folder = Path(__file__).parent
    sprites = {}
    for name in ("sword", "wand", *SPELLS):
        sprites[name] = pygame.image.load(str(folder / (name + ".png")))
    return sprites
