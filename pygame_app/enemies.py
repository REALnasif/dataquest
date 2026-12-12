import math

import pygame

import config as c


class Enemy:
    def __init__(self, center, kind="physical", difficulty="easy"): 
        stats = c.DIFFICULTY_STATS[difficulty] 
 
        self.kind = kind 
        self.max_hp = stats["health"] 
        self.hp = self.max_hp 
        self.physical_damage = stats["physical_damage"] 
        self.magic_damage = stats["magic_damage"] 
 
        self.sprite_height = 200 
        self.xp_reward = 20
 
        if kind == "magic": 
            self.sprite_height = 270 
            self.xp_reward = 40
 
        self.rect = pygame.Rect(0, 0, 110, 110) 
        self.rect.center = center 
        self.x, self.y = center 
        self.next_attack = 0

    def update(self, player, now):
        dx = player.rect.centerx - self.x
        dy = player.rect.centery - self.y
        distance = math.hypot(dx, dy)
        attack_range = 120
        attack_delay = 900
        if self.kind == "magic":
            attack_range = 520
            attack_delay = 1600
        if distance > attack_range:
            self.x += dx / distance * 2
            self.y += dy / distance * 2
            self.rect.center = (round(self.x), round(self.y))
        elif now >= self.next_attack:
            self.next_attack = now + attack_delay
            if self.kind == "magic":
                return EnemyProjectile(self.rect.center, player.rect.center)
            player.take_damage(8)

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)


class Boss(Enemy):
    def __init__(self, center, difficulty="easy"):
        super().__init__(center, "physical", difficulty)
        self.kind = "boss"
        self.max_hp = c.DIFFICULTY_STATS[difficulty]["health"] * 8
        self.hp = self.max_hp
        self.sprite_height = 430
        self.xp_reward = 200
        self.next_slash = 0
        self.next_bats = 9000

    def update(self, player, now):
        dx = player.rect.centerx - self.x
        dy = player.rect.centery - self.y
        distance = math.hypot(dx, dy)
        if distance > 330:
            self.x += dx / distance * 1.4
            self.y += dy / distance * 1.4
            self.rect.center = (round(self.x), round(self.y))

        if now >= self.next_bats:
            self.next_bats = now + 18000
            bats = EnemyProjectile(self.rect.center, player.rect.center, 16,
                                   kind="boss_bat", speed=6)
            bats.radius = 38
            return [bats]
        if now >= self.next_slash:
            self.next_slash = now + 2200
            slash = EnemyProjectile(self.rect.center, player.rect.center, 24,
                                    kind="boss_slash", speed=16)
            slash.radius = 56
            return [slash]
        return []


class EnemyProjectile: 
    def __init__(self, origin, target, damage=10, kind="enemy_magic", speed=7): 
        self.x, self.y = origin 
        self.damage = damage 
 
        dx = target[0] - self.x 
        dy = target[1] - self.y 
        distance = max(1, math.hypot(dx, dy)) 
 
        self.vx = dx / distance * speed
        self.vy = dy / distance * speed
        self.angle = math.degrees(math.atan2(dy, dx))
 
        self.radius = 14 
        self.color = (195, 105, 255) 
        self.kind = kind
        self.frames_left = 180 if speed < 10 else 90
 
    def update(self, player): 
        self.x += self.vx 
        self.y += self.vy 
        self.frames_left -= 1 
 
        if player.rect.collidepoint(self.x, self.y): 
            player.take_damage(self.damage) 
            return False 
 
        if self.frames_left <= 0: 
            return False 
 
        if self.x < 0 or self.x > c.DESIGN_WIDTH: 
            return False 
 
        if self.y < 0 or self.y > c.DESIGN_HEIGHT: 
            return False 
 
        return True 
