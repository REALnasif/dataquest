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
            if item["slot"] == "spell":
                for slot in ("spell_q", "spell_e"):
                    if self.equipped[slot] is None:
                        self.equipped[slot] = item
                        break
            elif self.equipped[item["slot"]] is None:
                self.equipped[item["slot"]] = item
        self.level = 1 
        self.xp = 0 
        self.xp_needed = 100 
        self.skill_points = 0 
        self.skill_upgrades = {"spell": 0, "physical": 0, "health": 0}
        self.reset()

    @property
    def max_hp(self):
        return c.PLAYER_MAX_HP + self.skill_upgrades["health"] * c.HEALTH_PER_SKILL_POINT

    def power_bonus(self, damage_type):
        skill = "physical" if damage_type == "Physical" else "spell"
        return self.skill_upgrades[skill] * c.POWER_PER_SKILL_POINT

    def spend_skill_point(self, skill):
        if self.skill_points <= 0 or skill not in self.skill_upgrades:
            return False
        self.skill_points -= 1
        self.skill_upgrades[skill] += 1
        if skill == "health":
            self.hp = min(self.max_hp, self.hp + c.HEALTH_PER_SKILL_POINT)
        return True

    def equip(self, item, slot=None):
        if item not in self.inventory:
            return
        if item["slot"] == "spell":
            if slot not in ("spell_q", "spell_e"):
                return
            # Moving a spell swaps the two slots rather than duplicating it.
            for other in ("spell_q", "spell_e"):
                if other != slot and self.equipped[other] is item:
                    self.equipped[other] = self.equipped[slot]
            self.equipped[slot] = item
        else:
            self.equipped[item["slot"]] = item

    def unequip(self, slot):
        self.equipped[slot] = None

    def reset(self):
        self.rect.center = c.PLAYER_START
        self.hp = self.max_hp
        self.aim = (1.0, 0.0)
        self.next_swing = 0
        self.spell_ready_times = {}
        self.spell_effects = []
        self.swing_until = 0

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

    def cast_spell(self, slot, now):
        spell = self.equipped.get(slot)
        if not spell or spell["slot"] != "spell":
            return None
        if now < self.spell_ready_times.get(spell["icon"], 0):
            return None
        if spell["effect"] == "heal" and self.hp >= self.max_hp:
            return None
        self.spell_ready_times[spell["icon"]] = now + spell["cooldown"]
        self.spell_effects = [(item, until) for item, until in self.spell_effects
                              if until > now]
        if spell.get("duration"):
            self.spell_effects.append((spell, now + spell["duration"]))
        return spell

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)

    def gain_xp(self, amount): 
        self.xp += amount 
 
        while self.xp >= self.xp_needed: 
            self.xp -= self.xp_needed 
            self.level += 1 
            self.skill_points += 1 
            self.xp_needed += 50    
