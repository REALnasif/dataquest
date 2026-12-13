# Data Quest

**this was made with ai i need to rewrite my own **

Keep all the project `.py` files and PNG files together in one folder.

Open that folder in VS Code and run:

```sh
python3 main.py
```

In VS Code, press **F5** and choose **Run Data Quest**. This runs `main.py` even when another file is open. The small Run button at the top right runs whichever Python file is currently open; both `main.py` and `game.py` now start the game.

The project uses Python and Pygame only. If your Chromebook uses `python` instead of `python3`, run `python main.py`. Use the Python installation that has Pygame installed.

On this Windows computer, the project environment already has Pygame. Run it with:

```powershell
python main.py
```

`main.py` will use the project's `.venv` automatically if the selected Python lacks Pygame. VS Code's Run button can run `main.py` the same way. On the school Chromebook, use its school-approved Python/Pygame environment; a Windows `.venv` cannot run there.

`player.py`, `enemies.py`, `combat.py`, and `rooms.py` hold the combat and room rules. `items.py` defines the starting equipment; `stats.py` and `analyze_data.py` are placeholders. The `assets` and `data` folders are ready; the current PNG files stay beside `graphics.py` until their paths are changed.

Move with **WASD**. In a dungeon, **left click** uses the equipped weapon toward the mouse: the sword swings and the wand fires a magic shot. **Q** and **E** cast their equipped spells (Fireball and Whirlwind by default). Fireball has a four-second cooldown; Whirlwind has a 2.5-second cooldown. Heal restores 30 HP with an eight-second cooldown and does not consume its cooldown at full health. The player has 120 HP; enemies have 60/90/120 HP on easy/medium/hard. Clear the first room of three physical enemies and one mage, then clear the second room of seven mages to open the portal to the third-room boss. The boss uses a direct red slash frequently and launches bats on a much longer cooldown. Its weapon stays in a fixed pose. Enemies now award slightly less XP, and dying resets the rooms so a new run starts with the first room uncleared.

In the lobby, open the inventory with the backpack button. The left side has a helmet slot above a chestplate slot, a weapon slot to their right, and two spell slots at the bottom (Q and E). You start with a Sword, Wand, Fireball, physical Whirlwind, and Heal in the item grid. The Sword, Fireball, and Whirlwind start equipped. Click a weapon in the grid to equip it. To assign any spell to either key, select the spell in the grid, then click the Q or E spell slot. Moving an already equipped spell to the other slot swaps the two spells. Click an equipped slot without a selected spell to remove it. Cooldowns belong to spells and stay with them when reassigned. The helmet and chestplate slots start empty. If a weapon or spell is removed, its attack key will do nothing until it is equipped again.

In a starting room, **Lobby (Esc)** returns to the lobby. In later rooms, **Back (Esc)** returns to the previous room. The dungeon HUD shows your level in yellow and current/required XP above a purple bar. The darker purple fills as XP increases; leveling carries extra XP into the next level and awards one skill point.

In the lobby inventory, open the **Skill points** tab. Click a power box to spend one available point: Spell power adds 5 magic damage/healing (Fireball, Wand, and Heal), Physical power adds 5 physical damage (Sword and Whirlwind), and Health adds 10 maximum HP plus 10 current HP. The yellow numbers show points invested in each power. Upgrades and progression stay with you between dungeon runs during the current game session; closing the game resets them.


All game artwork is stored as PNG files beside `main.py` and `graphics.py`.
Upload the Python files and these PNG files together to GitHub, keeping their names unchanged.
The new artwork files are `sword.png`, `wand.png`, `fireball.png`, `whirlwind.png`,
`enemy_physical.png`, `enemy_magic.png`, `room1_background.png`, `map1r2.png`, `map1r3.png`, `heal.png`, and `boss_slash.png`.
`room1_background.png` is the mob-free room used during gameplay; `map1r1.png` remains the original reference.
`pixel_art.py` is a small PNG loader; gameplay also loads the PNG files directly.
You do not need to upload `.venv` or `__pycache__`.
