SPELLS = {
    "fireball": {"name": "Fireball", "slot": "spell", "type": "Magic",
                 "icon": "fireball", "effect": "projectile", "cooldown": 4000,
                 "damage": 30, "color": (255, 110, 30)},
    "whirlwind": {"name": "Whirlwind", "slot": "spell", "type": "Physical",
                  "icon": "whirlwind", "effect": "area", "cooldown": 2500,
                  "damage": 20, "radius": 260, "duration": 400},
    "heal": {"name": "Heal", "slot": "spell", "type": "Magic",
             "icon": "heal", "effect": "heal", "cooldown": 8000,
             "healing": 30, "duration": 600},
}

STARTING_ITEMS = (
    {"name": "Sword", "slot": "weapon", "type": "Physical", "icon": "sword"},
    {"name": "Wand", "slot": "weapon", "type": "Magic", "icon": "wand"},
    *SPELLS.values(),
)
