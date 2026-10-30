import os
from pathlib import Path
import subprocess
import sys


def start_with_pygame():
    
    try:
        import pygame
    except ModuleNotFoundError as error:
        if error.name != "pygame":
            raise
        folder = Path(__file__).resolve().parent
        if os.name == "nt":
            project_python = folder / ".venv" / "Scripts" / "python.exe"
        else:
            project_python = folder / ".venv" / "bin" / "python"
        if project_python.is_file() and project_python.resolve() != Path(sys.executable).resolve():
            return subprocess.call(
                [str(project_python), str(folder / "main.py")] + sys.argv[1:],
                cwd=str(folder),
            )
        raise SystemExit("Pygame is missing from this Python. Use a Python environment with Pygame installed.")
    return None


def main():
    child_result = start_with_pygame()
    if child_result is not None:
        return child_result

    import pygame

    import config as c
    from game import Game
    from graphics import Renderer

    pygame.init()
    display = pygame.display.Info()
    scale = min(
        display.current_w * 0.9 / c.DESIGN_WIDTH,
        display.current_h * 0.85 / c.DESIGN_HEIGHT,
        1,
    )
    window = pygame.display.set_mode(
        (int(c.DESIGN_WIDTH * scale), int(c.DESIGN_HEIGHT * scale)),
        pygame.RESIZABLE,
    )
    pygame.display.set_caption("Data Quest")

    game = Game()
    renderer = Renderer(window)
    clock = pygame.time.Clock()

    while game.running:
        for event in pygame.event.get():
            game.handle_event(event, window.get_size())
        game.update(pygame.key.get_pressed())
        renderer.draw(game)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    return 0


if __name__ == "__main__":
    sys.exit(main())
