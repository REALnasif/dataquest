import pygame

import config as c
from combat import Projectile, area_at_enemies, swing_at_enemies
from enemies import Boss, Enemy
from graphics import fit_viewport
from player import Player
from rooms import BOSS_POSITION, MAGE_ROOM_POSITIONS, ROOM2_ENEMY_POSITIONS, ROOM2_MAGE_POSITION


class Game:
    def __init__(self):
        self.running = True
        self.screen = "menu"
        self.panel = None
        self.selected_spell = None
        self.difficulty = None
        self.map = None
        self.player = Player()
        self.enemies = []
        self.projectiles = []
        self.enemy_projectiles = []
        self.room_cleared = False
        self.cleared_rooms = set()

    def handle_event(self, event, window_size):
        if event.type == pygame.QUIT:
            self.running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if self.panel:
                    self.panel = None
                elif self.screen == "map1r2":
                    self.enter_room("map1r1")
                elif self.screen == "map1r3":
                    self.enter_room("map1r2")
                elif self.screen == "map1r1":
                    self.enter_room("map1")
                elif self.screen in c.START_ROOMS:
                    self.enter_room("lobby")
            elif self.screen in c.GAME_SCREENS and self.screen != "lobby":
                slot = {pygame.K_q: "spell_q", pygame.K_e: "spell_e"}.get(event.key)
                if slot:
                    self.cast_spell(slot, pygame.time.get_ticks())
        elif event.type in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONDOWN):
            viewport = fit_viewport(window_size)
            if not viewport.collidepoint(event.pos):
                return
            pos = (
                (event.pos[0] - viewport.x) * c.DESIGN_WIDTH / viewport.width,
                (event.pos[1] - viewport.y) * c.DESIGN_HEIGHT / viewport.height,
            )
            if self.screen in c.GAME_SCREENS and self.screen != "lobby":
                self.player.aim_at(pos)
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.handle_click(pos)

    def cast_spell(self, slot, now):
        spell = self.player.cast_spell(slot, now)
        if spell is None:
            return
        bonus = self.player.power_bonus(spell["type"])
        if spell["effect"] == "projectile":
            self.projectiles.append(Projectile(
                self.player, spell["damage"] + bonus, spell["color"], kind=spell["icon"]))
        elif spell["effect"] == "area":
            area_at_enemies(self.player, self.enemies, spell["damage"] + bonus, spell["radius"])
            self.remove_defeated_enemies()
        elif spell["effect"] == "heal":
            self.player.hp = min(self.player.max_hp, self.player.hp + spell["healing"] + bonus)

    def handle_click(self, pos):
        if self.screen == "menu":
            if c.MENU_PLAY.collidepoint(pos):
                self.enter_room("lobby")
            elif c.MENU_SETTINGS.collidepoint(pos):
                self.screen = "settings"
            elif c.MENU_EXIT.collidepoint(pos):
                self.running = False
        elif self.screen == "settings":
            if c.SETTINGS_BACK.collidepoint(pos):
                self.screen = "menu"
        elif self.screen == "lobby":
            self.click_lobby(pos)
        elif c.ROOM_BUTTON.collidepoint(pos):
            if self.screen == "map1r3":
                self.enter_room("map1r2")
            elif self.screen == "map1r2":
                self.enter_room("map1r1")
            elif self.screen == "map1r1":
                self.enter_room("map1")
            else:
                self.enter_room("lobby")
        elif self.player.use_weapon(pygame.time.get_ticks()):
            if self.player.equipped["weapon"]["icon"] == "wand":
                self.projectiles.append(Projectile(
                    self.player, 18 + self.player.power_bonus("Magic"), (185, 110, 255), kind="magic"))
            else:
                swing_at_enemies(self.player, self.enemies)
            self.remove_defeated_enemies()

    def click_lobby(self, pos):
        if self.panel == "playMenu":
            if c.PLAY_CLOSE.collidepoint(pos):
                self.panel = None
                return
            for name, button in c.DIFFICULTY_BUTTONS.items():
                if button.collidepoint(pos):
                    self.difficulty = name
                    return
            for name, button in c.MAP_BUTTONS.items():
                if button.collidepoint(pos):
                    self.map = name
                    return
            if c.PLAY_ENTER.collidepoint(pos) and self.difficulty and self.map:
                self.panel = None
                self.player.reset()
                self.enemies = []
                self.projectiles = []
                self.enemy_projectiles = []
                self.room_cleared = False
                self.cleared_rooms.clear()
                self.enter_room(self.map)
        elif self.panel:
            if c.PANEL_CLOSE.collidepoint(pos):
                self.panel = None
            elif c.INVENTORY_TAB.collidepoint(pos):
                self.panel = "inventory"
            elif c.SKILLS_TAB.collidepoint(pos):
                self.panel = "skills"
            elif self.panel == "skills":
                for skill, rect in c.SKILL_BUTTONS.items():
                    if rect.collidepoint(pos):
                        self.player.spend_skill_point(skill)
                        return
            elif self.panel == "inventory":
                for slot, rect in c.EQUIPMENT_SLOTS.items():
                    if rect.collidepoint(pos):
                        if slot in ("spell_q", "spell_e") and self.selected_spell:
                            self.player.equip(self.selected_spell, slot)
                        else:
                            self.player.unequip(slot)
                        self.selected_spell = None
                        return
                for item, rect in zip(self.player.inventory, c.INVENTORY_SLOTS):
                    if rect.collidepoint(pos):
                        if item["slot"] == "spell":
                            self.selected_spell = item
                        else:
                            self.player.equip(item)
                            self.selected_spell = None
                        return
        elif c.LOBBY_BACKPACK.collidepoint(pos):
            self.panel = "inventory"
            self.selected_spell = None
        elif c.LOBBY_BACK.collidepoint(pos):
            self.screen = "menu"
        elif c.LOBBY_PLAY.collidepoint(pos):
            self.panel = "playMenu"

    def enter_room(self, room): 
        self.screen = room 
        self.room_cleared = room in self.cleared_rooms
        self.player.rect.center = c.PLAYER_START 
        self.projectiles = [] 
        self.enemy_projectiles = [] 
        if room == "map1r1":
            self.enemies = []
        if room in {"map1r2", "map1r3"} and not self.room_cleared:
            self.player.rect.center = (960, 900)
            self.enemies = []
        if room in {"map1r1", "map1r2", "map1r3"} and not self.room_cleared:
            difficulty = self.difficulty 
 
            if difficulty is None: 
                difficulty = "easy" 
 
            self.enemies = [] 
 
            if room == "map1r1":
                for position in ROOM2_ENEMY_POSITIONS:
                    self.enemies.append(Enemy(position, "physical", difficulty))
                self.enemies.append(Enemy(ROOM2_MAGE_POSITION, "magic", difficulty))
            elif room == "map1r2":
                self.enemies = [Enemy(position, "magic", difficulty)
                                for position in MAGE_ROOM_POSITIONS]
            else:
                self.enemies = [Boss(BOSS_POSITION, difficulty)]

    def remove_defeated_enemies(self): 
        living_enemies = [] 
 
        for enemy in self.enemies: 
            if enemy.hp > 0: 
                living_enemies.append(enemy) 
            else: 
                self.player.gain_xp(enemy.xp_reward) 
 
        self.enemies = living_enemies 
 
        if self.screen in {"map1r1", "map1r2", "map1r3"} and not self.enemies:
            self.room_cleared = True
            self.cleared_rooms.add(self.screen)

    def update(self, keys):
        if self.screen not in c.GAME_SCREENS or (self.screen == "lobby" and self.panel):
            return

        if keys[pygame.K_d]:
            self.player.rect.x += c.PLAYER_SPEED
        if keys[pygame.K_a]:
            self.player.rect.x -= c.PLAYER_SPEED
        if keys[pygame.K_s]:
            self.player.rect.y += c.PLAYER_SPEED
        if keys[pygame.K_w]:
            self.player.rect.y -= c.PLAYER_SPEED
        self.limit_player()

        if self.screen in {"map1r1", "map1r2", "map1r3"}:
            now = pygame.time.get_ticks()
            for enemy in self.enemies:
                shot = enemy.update(self.player, now)
                if shot:
                    self.enemy_projectiles.extend(shot if isinstance(shot, list) else [shot])
            active_shots = []
            for shot in self.enemy_projectiles:
                if shot.update(self.player):
                    active_shots.append(shot)
            self.enemy_projectiles = active_shots
            if self.player.hp == 0:
                self.enemies = []
                self.cleared_rooms.clear()
                self.room_cleared = False
                self.enter_room("lobby")
                return

        active_shots = []
        for shot in self.projectiles:
            if shot.update(self.enemies):
                active_shots.append(shot)
        self.projectiles = active_shots
        self.remove_defeated_enemies()

        if self.screen == "map1" and c.MAP1_PORTAL.collidepoint(self.player.rect.midbottom):
            self.enter_room("map1r1")
        elif (self.screen == "map1r1" and self.room_cleared
              and c.ROOM2_PORTAL.collidepoint(self.player.rect.midbottom)):
            self.enter_room("map1r2")
        elif (self.screen == "map1r2" and self.room_cleared
              and c.ROOM3_PORTAL.collidepoint(self.player.rect.midbottom)):
            self.enter_room("map1r3")

    def limit_player(self):
        if self.screen == "map1":
            self.player.rect.bottom = max(180, min(self.player.rect.bottom, c.DESIGN_HEIGHT))
            half_width = 90 + (self.player.rect.bottom - 180) * 0.5
            self.player.rect.centerx = max(
                int(960 - half_width), min(self.player.rect.centerx, int(960 + half_width))
            )
        elif self.screen in {"map1r1", "map1r2", "map2"}:
            min_y = 850 if self.screen == "map2" else 180
            self.player.rect.bottom = max(min_y, min(self.player.rect.bottom, c.DESIGN_HEIGHT))
            self.player.rect.centerx = max(90, min(self.player.rect.centerx,
                                                   c.DESIGN_WIDTH - 90))
        else:
            self.player.rect.clamp_ip(pygame.Rect(0, 0, c.DESIGN_WIDTH, c.DESIGN_HEIGHT))


if __name__ == "__main__":
    from main import main

    main()
