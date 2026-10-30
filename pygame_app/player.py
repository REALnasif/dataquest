import math

import pygame

import config as c
from items import STARTING_ITEMS


class Player:
    def __init__(self):
        self.rect = pygame.Rect((0, 0), c.PLAYER_SIZE)
        self.inventory = []
        for item in STARTING_ITEMS:
            self.inventory.append(item.copy())
        self.equipped = {}
        for slot in c.EQUIPMENT_SLOTS:
            self.equipped[slot] = None
        for item in self.inventory:
            if self.equipped[item["slot"]] is None:
                self.equipped[item["slot"]] = item
        self.reset()

    def equip(self, item):
        if item in self.inventory:
            self.equipped[item["slot"]] = item

    def unequip(self, slot):
        self.equipped[slot] = None

    def reset(self):
        self.rect.center = c.PLAYER_START
        self.hp = c.PLAYER_MAX_HP
        self.aim = (1.0, 0.0)
        self.next_swing = 0
        self.next_fireball = 0
        self.next_whirlwind = 0
        self.swing_until = 0
        self.whirlwind_until = 0

    def aim_at(self, pos):
        dx = pos[0] - self.rect.centerx
        dy = pos[1] - self.rect.centery
        distance = math.hypot(dx, dy)
        if distance:
            self.aim = (dx / distance, dy / distance)

    def use_weapon(self, now):
        if not self.equipped["weapon"] or now < self.next_swing:
            return False
        self.next_swing = now + 450
        if self.equipped["weapon"]["icon"] == "sword":
            self.swing_until = now + 180
        return True

    def cast_fireball(self, now):
        if not self.equipped["spell_q"] or now < self.next_fireball:
            return False
        self.next_fireball = now + 900
        return True

    def cast_whirlwind(self, now):
        if not self.equipped["spell_e"] or now < self.next_whirlwind:
            return False
        self.next_whirlwind = now + 2500
        self.whirlwind_until = now + 300
        return True

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)
