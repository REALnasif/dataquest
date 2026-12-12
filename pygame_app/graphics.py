from pathlib import Path
import math

import pygame

import config as c
from items import SPELLS


def load_image(name, alpha=False):
    folder = Path(__file__).parent
    image = pygame.image.load(str(folder / name))
    if alpha:
        return image.convert_alpha()
    return image.convert()


def trim_transparent(image):
    bounds = image.get_bounding_rect()
    return image.subsurface(bounds).copy() if bounds.width and bounds.height else image


def fit_viewport(window_size):
    width, height = window_size
    scale = min(width / c.DESIGN_WIDTH, height / c.DESIGN_HEIGHT)
    viewport = pygame.Rect(
        0, 0,
        max(1, int(c.DESIGN_WIDTH * scale)),
        max(1, int(c.DESIGN_HEIGHT * scale)),
    )
    viewport.center = (width // 2, height // 2)
    return viewport


class Renderer:
    def __init__(self, screen):
        self.screen = screen
        self.backgrounds = {
            "menu": load_image("menu.png"),
            "lobby": load_image("lobby.png"),
            "settings": load_image("Settings.png"),
            "map1": load_image("map1.png", True),
            "map1r1": load_image("room1_background.png", True),
            "map2": load_image("map2.png", True),
        }
        self.backgrounds["map1r2"] = load_image("map1r2.png")
        self.backgrounds["map1r3"] = load_image("map1r3.png")
        self.panels = {
            "inventory": load_image("inventory.png", True),
            "skills": load_image("invSkillPoint.png", True),
            "playMenu": load_image("dungeon menu.png", True),
        }
        self.panels["skills"].blit(
            self.panels["inventory"], c.PANEL_CLOSE, c.PANEL_CLOSE
        )
        self.check = load_image("check.png", True)
        self.player = pygame.transform.scale(load_image("noob.png", True), c.PLAYER_SIZE)
        self.enemy_sprites = {}
        for kind in ("physical", "magic"):
            self.enemy_sprites[kind] = load_image(f"enemy_{kind}.png", True)
        self.enemy_sprites["boss"] = trim_transparent(load_image("boss (2).png", True))
        self.boss_weapon = trim_transparent(load_image("bossweapon (1).png", True))
        self.sprites = {}
        self.sprites["boss_slash"] = trim_transparent(load_image("boss_slash.png", True))
        self.sprites["boss_bat"] = trim_transparent(load_image("bossattack2 (1).png", True))
        for name in ("sword", "wand", *SPELLS):
            self.sprites[name] = load_image(name + ".png", True)
        self.cached_size = None

    def draw(self, game):
        viewport = fit_viewport(self.screen.get_size())
        if viewport.size != self.cached_size:
            self.scaled_backgrounds = {}
            for name, image in self.backgrounds.items():
                self.scaled_backgrounds[name] = pygame.transform.smoothscale(image, viewport.size)
            self.scaled_panels = {}
            for name, image in self.panels.items():
                self.scaled_panels[name] = pygame.transform.smoothscale(image, viewport.size)
            scale = viewport.width / c.DESIGN_WIDTH
            width = max(1, int(c.PLAYER_SIZE[0] * scale))
            height = max(1, int(c.PLAYER_SIZE[1] * scale))
            self.scaled_player = pygame.transform.smoothscale(self.player, (width, height))
            self.cached_size = viewport.size

        self.screen.fill("black")
        self.screen.blit(self.scaled_backgrounds[game.screen], viewport)

        if game.screen in c.GAME_SCREENS:
            scale = viewport.width / c.DESIGN_WIDTH

            if game.screen != "lobby":
                self.draw_enemies(game, viewport)
                self.draw_projectiles(game, viewport)

            self.screen.blit(self.scaled_player, (
                viewport.x + int(game.player.rect.x * scale),
                viewport.y + int(game.player.rect.y * scale),
            ))

            if game.screen != "lobby":
                self.draw_combat_ui(game, viewport)

        if game.screen in c.START_ROOMS:
            self.draw_room_button(viewport, "Lobby (Esc)")
        elif game.screen in {"map1r1", "map1r2", "map1r3"}:
            self.draw_room_button(viewport, "Back (Esc)")

        if game.screen in {"map1r1", "map1r2", "map1r3"}:
            status = "Defeat enemies to open portal" if not game.room_cleared else "Portal open"
            if game.screen == "map1r2":
                status = "Defeat the mages to open portal" if not game.room_cleared else "Portal open"
            elif game.screen == "map1r3":
                status = "Defeat the boss" if not game.room_cleared else "Boss defeated"
            self.draw_text(status, (340, 50), viewport, "white", 42)

        if game.screen == "lobby" and game.panel:
            self.screen.blit(self.scaled_panels[game.panel], viewport)
            if game.panel == "playMenu":
                if game.difficulty:
                    self.draw_check(c.DIFFICULTY_BUTTONS[game.difficulty], viewport)
                if game.map:
                    self.draw_check(c.MAP_CHECKS[game.map], viewport)
            elif game.panel == "inventory":
                self.draw_inventory(game, viewport)
            elif game.panel == "skills":
                self.draw_skills(game, viewport)

    def draw_check(self, button, viewport):
        scale = viewport.width / c.DESIGN_WIDTH
        size = (max(1, int(button.width * scale)), max(1, int(button.height * scale)))
        check = pygame.transform.smoothscale(self.check, size)
        self.screen.blit(check, (
            viewport.x + int(button.x * scale),
            viewport.y + int(button.y * scale),
        ))

    def draw_room_button(self, viewport, label):
        rect = self.to_screen_rect(c.ROOM_BUTTON, viewport)
        pygame.draw.rect(self.screen, (20, 30, 50), rect)
        text = self.scaled_text(label, "white", viewport)
        self.screen.blit(text, text.get_rect(center=rect.center))

    def to_screen_rect(self, rect, viewport):
        scale = viewport.width / c.DESIGN_WIDTH
        return pygame.Rect(
            viewport.x + int(rect.x * scale),
            viewport.y + int(rect.y * scale),
            max(1, int(rect.width * scale)),
            max(1, int(rect.height * scale)),
        )

    def scaled_text(self, label, color, viewport, size=40):
        font = pygame.font.Font(None, size)
        text = font.render(label, True, color)
        scale = viewport.width / c.DESIGN_WIDTH
        return pygame.transform.smoothscale(text, (
            max(1, int(text.get_width() * scale)),
            max(1, int(text.get_height() * scale)),
        ))

    def draw_text(self, label, pos, viewport, color="white", size=40):
        scale = viewport.width / c.DESIGN_WIDTH
        self.screen.blit(self.scaled_text(label, color, viewport, size), (
            viewport.x + int(pos[0] * scale),
            viewport.y + int(pos[1] * scale),
        ))

    def draw_enemies(self, game, viewport):
        if game.screen not in {"map1r1", "map1r2", "map1r3"}:
            return
        for enemy in game.enemies:
            rect = self.to_screen_rect(enemy.rect, viewport)
            source = self.enemy_sprites[enemy.kind]
            height = max(1, int(enemy.sprite_height * viewport.width / c.DESIGN_WIDTH))
            width = max(1, round(source.get_width() * height / source.get_height()))
            sprite = pygame.transform.scale(source, (width, height))
            self.screen.blit(sprite, sprite.get_rect(midbottom=rect.midbottom))
            if enemy.kind == "boss":
                weapon = pygame.transform.scale(self.boss_weapon,
                    (max(1, int(250 * viewport.width / c.DESIGN_WIDTH)),
                     max(1, int(250 * viewport.width / c.DESIGN_WIDTH))))
                self.screen.blit(weapon, weapon.get_rect(center=(
                    rect.centerx, rect.centery + int(35 * viewport.width / c.DESIGN_WIDTH))))
            bar = pygame.Rect(enemy.rect.x, enemy.rect.y - 24, enemy.rect.width, 14)
            pygame.draw.rect(self.screen, (65, 20, 20), self.to_screen_rect(bar, viewport))
            bar.width = int(bar.width * enemy.hp / enemy.max_hp)
            if bar.width:
                pygame.draw.rect(self.screen, (60, 220, 90),
                                 self.to_screen_rect(bar, viewport))

    def draw_projectiles(self, game, viewport):
        scale = viewport.width / c.DESIGN_WIDTH
        for shot in game.projectiles + game.enemy_projectiles:
            center = (viewport.x + int(shot.x * scale),
                      viewport.y + int(shot.y * scale))
            if shot.kind in self.sprites:
                source = self.sprites[shot.kind]
                if shot.kind == "boss_slash":
                    width = max(1, int(160 * scale))
                    height = max(1, round(source.get_height() * width / source.get_width()))
                elif shot.kind == "boss_bat":
                    width = max(1, int(145 * scale))
                    height = max(1, round(source.get_height() * width / source.get_width()))
                else:
                    width = max(1, int(48 * scale))
                    height = max(1, int(60 * scale))
                sprite = pygame.transform.scale(source, (width, height))
                if shot.kind == "boss_slash":
                    sprite = pygame.transform.rotate(sprite, -shot.angle)
                self.screen.blit(sprite, sprite.get_rect(center=center))
            else:
                pygame.draw.circle(self.screen, shot.color, center,
                                   max(1, int(shot.radius * scale)))

    def draw_combat_ui(self, game, viewport):
        scale = viewport.width / c.DESIGN_WIDTH
        center = (viewport.x + int(game.player.rect.centerx * scale),
                  viewport.y + int(game.player.rect.centery * scale))
        now = pygame.time.get_ticks()
        aim_x, aim_y = game.player.aim
        weapon = game.player.equipped["weapon"]
        if weapon:
            sprite = self.sprites[weapon["icon"]]
            sprite = pygame.transform.scale(sprite, (
                max(1, int(sprite.get_width() * 2.5 * scale)),
                max(1, int(sprite.get_height() * 2.5 * scale))))
            angle = -math.degrees(math.atan2(aim_y, aim_x)) - 90
            sprite = pygame.transform.rotate(sprite, angle)
            position = (center[0] + int(80 * aim_x * scale),
                        center[1] + int(80 * aim_y * scale))
            self.screen.blit(sprite, sprite.get_rect(center=position))
        if now < game.player.swing_until:
            radius = max(1, int(c.SWING_RANGE * scale))
            arc_rect = pygame.Rect(center[0] - radius, center[1] - radius,
                                   radius * 2, radius * 2)
            angle = math.atan2(-game.player.aim[1], game.player.aim[0])
            pygame.draw.arc(self.screen, (255, 220, 90), arc_rect,
                            angle - math.pi / 3, angle + math.pi / 3,
                            max(2, int(15 * scale)))
        for spell, until in game.player.spell_effects:
            if now >= until:
                continue
            if spell["effect"] == "area":
                diameter = max(1, int(spell["radius"] * 2 * scale))
                effect = pygame.transform.scale(self.sprites[spell["icon"]], (diameter, diameter))
                effect = pygame.transform.rotate(effect, (until - now) * 0.6)
                self.screen.blit(effect, effect.get_rect(center=center))
            elif spell["effect"] == "heal":
                size = max(1, int(80 * scale))
                effect = pygame.transform.scale(self.sprites[spell["icon"]], (size, size))
                self.screen.blit(effect, effect.get_rect(
                    midbottom=(center[0], center[1] - int(100 * scale))))

        bar = self.to_screen_rect(pygame.Rect(1460, 35, 400, 44), viewport)
        pygame.draw.rect(self.screen, (70, 20, 25), bar)
        health = bar.copy()
        health.width = int(bar.width * game.player.hp / game.player.max_hp)
        if health.width:
            pygame.draw.rect(self.screen, (45, 210, 85), health)
        player = game.player 
 
        self.draw_text( 
            f"HP: {player.hp}/{player.max_hp}", 
            (1500, 90), viewport 
        ) 
 
        self.draw_progress(player, viewport)
        for index, slot in enumerate(("spell_q", "spell_e")):
            spell = game.player.equipped[slot]
            ready_time = game.player.spell_ready_times.get(spell["icon"], 0) if spell else 0
            status = self.spell_status(spell, ready_time, now)
            self.draw_text(f"{slot[-1].upper()}: {status}",
                           (1460, 320 + index * 40), viewport, "white", 34)
        self.draw_text("Left click: weapon    Q / E: cast equipped spells",
                       (35, 1000), viewport, "white", 36)

    def draw_progress(self, player, viewport):
        # Draw in design coordinates, then scale with the rest of the HUD.
        widget = pygame.Surface((410, 140), pygame.SRCALPHA)
        frame = (199, 209, 217)
        pygame.draw.rect(widget, frame, (90, 72, 320, 68))
        pygame.draw.rect(widget, frame, (0, 15, 130, 125), border_radius=40)
        pygame.draw.rect(widget, (95, 101, 104), (10, 25, 110, 105), border_radius=32)
        label_font = pygame.font.Font(None, 30)
        label = label_font.render("Level", True, "white")
        widget.blit(label, label.get_rect(midtop=(65, 0)))
        number = pygame.font.Font(None, 88).render(str(player.level), True, (255, 245, 0))
        widget.blit(number, number.get_rect(center=(65, 81)))
        xp = label_font.render(f"{player.xp}/{player.xp_needed}", True, (30, 30, 35))
        widget.blit(xp, (140, 74))
        track = pygame.Rect(140, 102, 250, 32)
        pygame.draw.rect(widget, (226, 165, 236), track, border_radius=16)
        fraction = max(0, min(1, player.xp / player.xp_needed))
        if fraction > 0:
            fill = track.copy()
            fill.width = max(1, round(track.width * fraction))
            pygame.draw.rect(widget, (198, 94, 218), fill, border_radius=16)
        rect = self.to_screen_rect(pygame.Rect(1450, 145, 410, 140), viewport)
        self.screen.blit(pygame.transform.smoothscale(widget, rect.size), rect)

    def draw_skills(self, game, viewport):
        player = game.player
        # Cover the placeholders baked into the panel, keeping its original art.
        pygame.draw.rect(self.screen, (180, 180, 180),
                         self.to_screen_rect(pygame.Rect(155, 80, 650, 65), viewport))
        self.draw_text(f"Skill points: {player.skill_points}", (168, 90), viewport,
                       (20, 20, 20), 56)
        descriptions = {
            "spell": (f"+{c.POWER_PER_SKILL_POINT} magic power", "Damage and healing"),
            "physical": (f"+{c.POWER_PER_SKILL_POINT} physical power", "Weapons and spells"),
            "health": (f"+{c.HEALTH_PER_SKILL_POINT} maximum HP", f"Max HP: {player.max_hp}"),
        }
        scale = viewport.width / c.DESIGN_WIDTH
        for skill, button in c.SKILL_BUTTONS.items():
            rect = self.to_screen_rect(button, viewport)
            pygame.draw.rect(self.screen, (128, 128, 128), rect,
                             border_radius=max(1, int(50 * scale)))
            text = self.scaled_text(str(player.skill_upgrades[skill]),
                                    (255, 222, 90), viewport, 66)
            self.screen.blit(text, text.get_rect(center=(rect.centerx - int(30 * scale), rect.centery)))
            color = (255, 222, 90) if player.skill_points else (165, 165, 165)
            plus = self.scaled_text("+", color, viewport, 66)
            self.screen.blit(plus, plus.get_rect(center=(rect.right - int(55 * scale), rect.centery)))
            if player.skill_points:
                pygame.draw.rect(self.screen, (255, 222, 90), rect,
                                 max(1, int(3 * scale)), border_radius=max(1, int(50 * scale)))
            for index, line in enumerate(descriptions[skill]):
                self.draw_text(line, (490, button.y + 45 + index * 38), viewport,
                               (35, 35, 35), 32)
        message = "Click a power to spend 1 point." if player.skill_points else "Level up to earn skill points."
        self.draw_text(message, (165, 970), viewport, (35, 35, 35), 30)

    def spell_status(self, item, ready_time, now):
        if item is None:
            return "empty"
        if now >= ready_time:
            return item["name"] + " ready"
        seconds = (ready_time - now) / 1000
        return f"{item['name']} {seconds:.1f}s"

    def draw_inventory(self, game, viewport):
        self.draw_text("Equipped gear", (180, 105), viewport, (40, 40, 40), 44)
        self.draw_text("Click gear to equip/remove. Select a spell, then click Q or E.",
                       (155, 920), viewport, (40, 40, 40), 28)
        if game.selected_spell:
            self.draw_text(f"{game.selected_spell['name']} selected: click the Q or E spell slot.",
                           (155, 960), viewport, (20, 80, 30), 28)
        for slot_name, rect in c.EQUIPMENT_SLOTS.items():
            item = game.player.equipped[slot_name]
            if item:
                self.draw_item(item, rect, viewport, True,
                               {"weapon": "M1", "spell_q": "Q", "spell_e": "E"}.get(slot_name))
            else:
                labels = {"helmet": "Helmet", "chestplate": "Chestplate",
                          "weapon": "Weapon", "spell_q": "Q spell", "spell_e": "E spell"}
                screen_rect = self.to_screen_rect(rect, viewport)
                label = self.scaled_text(labels[slot_name], (225, 225, 225), viewport, 30)
                self.screen.blit(label, label.get_rect(center=screen_rect.center))

        for item, rect in zip(game.player.inventory, c.INVENTORY_SLOTS):
            equipped_slot = next((slot for slot, equipped in game.player.equipped.items()
                                  if equipped is item), None)
            self.draw_item(item, rect, viewport,
                           equipped_slot is not None,
                           {"weapon": "M1", "spell_q": "Q", "spell_e": "E"}.get(equipped_slot))
            if game.selected_spell is item:
                pygame.draw.rect(self.screen, (40, 210, 255),
                                 self.to_screen_rect(rect, viewport), 3)

    def draw_item(self, item, slot, viewport, equipped, key=None):
        scale = viewport.width / c.DESIGN_WIDTH
        screen_slot = self.to_screen_rect(slot, viewport)
        if equipped:
            pygame.draw.rect(self.screen, (255, 215, 85), screen_slot,
                             max(2, int(5 * scale)), border_radius=max(1, int(25 * scale)))
        center = (screen_slot.centerx, screen_slot.y + int(65 * scale))
        icon = item["icon"]
        if icon in self.sprites:
            sprite = self.sprites[icon]
            factor = min(88 / sprite.get_width(), 88 / sprite.get_height()) * scale
            sprite = pygame.transform.scale(sprite, (
                max(1, round(sprite.get_width() * factor)),
                max(1, round(sprite.get_height() * factor))))
            self.screen.blit(sprite, sprite.get_rect(center=center))

        name = self.scaled_text(item["name"], "white", viewport, 29)
        self.screen.blit(name, name.get_rect(center=(
            screen_slot.centerx, screen_slot.bottom - int(25 * scale))))
        color = (255, 225, 175)
        if item["type"] == "Magic":
            color = (215, 240, 255)
        kind = self.scaled_text(item["type"], color, viewport, 26)
        self.screen.blit(kind, (screen_slot.x + int(9 * scale),
                                screen_slot.y + int(6 * scale)))
        if key:
            label = self.scaled_text(key, "white", viewport, 26)
            self.screen.blit(label, (screen_slot.right - label.get_width() - int(8 * scale),
                                     screen_slot.y + int(6 * scale)))
