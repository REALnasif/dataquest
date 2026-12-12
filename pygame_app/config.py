import pygame


DESIGN_WIDTH = 1920
DESIGN_HEIGHT = 1080
PLAYER_SIZE = (180, 180)
PLAYER_START = (960, 900)
PLAYER_SPEED = 7
PLAYER_MAX_HP = 120
POWER_PER_SKILL_POINT = 5
HEALTH_PER_SKILL_POINT = 10
SWING_RANGE = 250
SWING_DAMAGE = 25

START_ROOMS = {"map1", "map2"}
GAME_SCREENS = {"lobby", "map1", "map1r1", "map1r2", "map1r3", "map2"}

MENU_PLAY = pygame.Rect(730, 575, 420, 135)
MENU_SETTINGS = pygame.Rect(730, 730, 420, 140)
MENU_EXIT = pygame.Rect(730, 905, 420, 140)
SETTINGS_BACK = pygame.Rect(100, 50, 300, 500)

LOBBY_BACK = pygame.Rect(27, 21, 365, 150)
LOBBY_BACKPACK = pygame.Rect(1735, 742, 153, 151)
LOBBY_PLAY = pygame.Rect(1470, 900, 420, 140)

PANEL_CLOSE = pygame.Rect(1735, 49, 131, 118)
INVENTORY_TAB = pygame.Rect(45, 110, 55, 442)
SKILLS_TAB = pygame.Rect(45, 553, 55, 413)
SKILL_BUTTONS = {
    "spell": pygame.Rect(112, 243, 334, 177),
    "physical": pygame.Rect(119, 516, 334, 177),
    "health": pygame.Rect(130, 770, 335, 177),
}
PLAY_CLOSE = pygame.Rect(1240, 130, 121, 100)
PLAY_ENTER = pygame.Rect(800, 880, 270, 90)

DIFFICULTY_BUTTONS = {
    "easy": pygame.Rect(930, 370, 100, 90),
    "medium": pygame.Rect(930, 490, 100, 90),
    "hard": pygame.Rect(930, 610, 100, 90),
}
MAP_BUTTONS = {
    "map1": pygame.Rect(535, 160, 320, 70),
    "map2": pygame.Rect(535, 440, 320, 60),
}
MAP_CHECKS = {
    "map1": pygame.Rect(790, 220, 100, 70),
    "map2": pygame.Rect(790, 500, 100, 70),
}

ROOM_BUTTON = pygame.Rect(35, 25, 245, 70)
MAP1_PORTAL = pygame.Rect(830, 0, 180, 240)
ROOM2_PORTAL = pygame.Rect(820, 0, 200, 210)
ROOM3_PORTAL = pygame.Rect(820, 0, 200, 210)

EQUIPMENT_SLOTS = {
    "helmet": pygame.Rect(190, 194, 158, 145),
    "chestplate": pygame.Rect(190, 490, 158, 145),
    "weapon": pygame.Rect(385, 345, 158, 145),
    "spell_q": pygame.Rect(129, 730, 158, 145),
    "spell_e": pygame.Rect(325, 730, 158, 145),
}
INVENTORY_SLOTS = []
for row in range(5):
    for column in range(5):
        slot = pygame.Rect(890 + column * 172, 96 + row * 157, 158, 145)
        INVENTORY_SLOTS.append(slot)
        
DIFFICULTY_STATS = { 
    "easy": { 
        "health": 60, 
        "physical_damage": 8, 
        "magic_damage": 10 
    }, 
    "medium": { 
        "health": 90, 
        "physical_damage": 12, 
        "magic_damage": 15 
    }, 
    "hard": { 
        "health": 120, 
        "physical_damage": 16, 
        "magic_damage": 20 
    } 
} 
