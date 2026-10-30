from pathlib import Path

import pygame


def make_sprites():
    folder = Path(__file__).parent
    sprites = {}
    for name in ("sword", "wand", "fireball", "whirlwind"):
        sprites[name] = pygame.image.load(str(folder / (name + ".png")))
    return sprites
