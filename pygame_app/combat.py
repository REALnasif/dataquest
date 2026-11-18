import math

import config as c


def swing_at_enemies(player, enemies):
    for enemy in enemies:
        dx = enemy.rect.centerx - player.rect.centerx
        dy = enemy.rect.centery - player.rect.centery
        distance = math.hypot(dx, dy)
        if distance and distance <= c.SWING_RANGE:
            facing = (dx * player.aim[0] + dy * player.aim[1]) / distance
            if facing >= 0.5:
                enemy.take_damage(c.SWING_DAMAGE + player.power_bonus("Physical"))


def area_at_enemies(player, enemies, damage, radius):
    for enemy in enemies:
        if math.hypot(player.rect.centerx - enemy.rect.centerx,
                      player.rect.centery - enemy.rect.centery) <= radius:
            enemy.take_damage(damage)


class Projectile:
    def __init__(self, player, damage=30, color=(255, 110, 30), kind="fireball"):
        self.x, self.y = player.rect.center
        self.vx = player.aim[0] * 16
        self.vy = player.aim[1] * 16
        self.radius = 18
        self.damage = damage
        self.color = color
        self.kind = kind
        self.frames_left = 65

    def update(self, enemies):
        self.x += self.vx
        self.y += self.vy
        self.frames_left -= 1
        for enemy in enemies:
            distance = math.hypot(self.x - enemy.rect.centerx, self.y - enemy.rect.centery)
            if distance < self.radius + enemy.rect.width / 2:
                enemy.take_damage(self.damage)
                return False
        return (self.frames_left > 0 and 0 <= self.x <= c.DESIGN_WIDTH
                and 0 <= self.y <= c.DESIGN_HEIGHT)
