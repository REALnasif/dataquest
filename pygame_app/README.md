# Data Quest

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

Move with **WASD**. In a dungeon, **left click** uses the equipped weapon toward the mouse: the sword swings and the wand fires a magic shot. **Q** casts Fireball and **E** uses a physical Whirlwind. The player has 100 HP. In the second room, defeat three sword enemies and one ranged magic enemy to open the top portal. The next room currently has a simple placeholder background.

In the lobby, open the inventory with the backpack button. The left side has a helmet slot above a chestplate slot, a weapon slot to their right, and two spell slots at the bottom (Q and E). You start with a Sword, Wand, Fireball, and physical Whirlwind in the item grid. The Sword, Fireball, and Whirlwind start equipped. Click an item in the grid to equip it; click an equipped slot to remove it. The helmet and chestplate slots start empty. If a weapon or spell is removed, its attack key will do nothing until it is equipped again.

In a starting room, **Lobby (Esc)** returns to the lobby. In later rooms, **Back (Esc)** returns to the previous room. Leveling and skill points have not been added yet.


All game artwork is stored as PNG files beside `main.py` and `graphics.py`.
Upload the Python files and these PNG files together to GitHub, keeping their names unchanged.
The new artwork files are `sword.png`, `wand.png`, `fireball.png`, `whirlwind.png`,
`enemy_physical.png`, `enemy_magic.png`, `room1_background.png`, and `map1r2.png`.
`room1_background.png` is the mob-free room used during gameplay; `map1r1.png` remains the original reference.
`pixel_art.py` is a small PNG loader; gameplay also loads the PNG files directly.
You do not need to upload `.venv` or `__pycache__`.
