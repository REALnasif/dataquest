import pygame

pygame.init()

info = pygame.display.Info()

DESIGN_WIDTH, DESIGN_HEIGHT = 1920, 1080
window_scale = min(info.current_w * 0.9 / DESIGN_WIDTH,
                   info.current_h * 0.85 / DESIGN_HEIGHT, 1)
WIDTH = int(DESIGN_WIDTH * window_scale)
HEIGHT = int(DESIGN_HEIGHT * window_scale)

screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("Data Quest")
clock = pygame.time.Clock()


def fit_viewport(window_size):
    
    width, height = window_size
    scale = min(width / DESIGN_WIDTH, height / DESIGN_HEIGHT)
    viewport = pygame.Rect(0, 0, max(1, int(DESIGN_WIDTH * scale)),
                           max(1, int(DESIGN_HEIGHT * scale)))
    viewport.center = (width // 2, height // 2)
    return viewport


menu_img = pygame.image.load("menu.png").convert()
lobby_img = pygame.image.load("lobby.png").convert()
settings_img = pygame.image.load("Settings.png").convert()
panel_images = {
    "inventory": pygame.image.load("inventory.png").convert_alpha(),
    "skills": pygame.image.load("invSkillPoint.png").convert_alpha(),
}

play_button = pygame.Rect(730, 575, 420, 135)
settings_button = pygame.Rect(730, 730, 420, 140)
exit_button = pygame.Rect(730, 905, 420, 140)           
back_button = pygame.Rect(100,50,300,500)
lobby_back_button = pygame.Rect(27, 21, 365, 150)
backpack_button = pygame.Rect(1735, 742, 153, 151)
inventory_tab = pygame.Rect(45, 110, 55, 442)
skills_tab = pygame.Rect(45, 553, 55, 413)
panel_close_button = pygame.Rect(1735, 49, 131, 118)

# Reuse the inventory close button on the skill-points panel.
panel_images["skills"].blit(panel_images["inventory"],
                            panel_close_button, panel_close_button)

current_screen = "menu"
active_panel = None
backgrounds = {"menu": menu_img, "lobby": lobby_img, "settings": settings_img}
cached_size = None
scaled_backgrounds = {}
scaled_panels = {}

running = True

while running:

    for event in pygame.event.get():

    
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            active_panel = None

   
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            viewport = fit_viewport(screen.get_size())
            
            if not viewport.collidepoint(event.pos):
                continue
            mouse_pos = ((event.pos[0] - viewport.x) * DESIGN_WIDTH / viewport.width,
                         (event.pos[1] - viewport.y) * DESIGN_HEIGHT / viewport.height)
            print("Clicked:", mouse_pos)

            if current_screen == "menu":
           

                if play_button.collidepoint(mouse_pos):
                    print("PLAY BUTTON CLICKED")
                    current_screen = "lobby"

                if settings_button.collidepoint(mouse_pos):
                    print("SETTINGS BUTTON CLICKED")
                    current_screen = "settings"      
                    
                if exit_button.collidepoint(mouse_pos):
                    print("EXIT BUTTON CLICKED")
                    running = False    
            elif current_screen == "lobby":
                # An open panel receives clicks before the lobby underneath it.
                if active_panel is not None:
                    if panel_close_button.collidepoint(mouse_pos):
                        active_panel = None
                    elif inventory_tab.collidepoint(mouse_pos):
                        active_panel = "inventory"
                    elif skills_tab.collidepoint(mouse_pos):
                        active_panel = "skills"
                elif backpack_button.collidepoint(mouse_pos):
                    active_panel = "inventory"
                elif lobby_back_button.collidepoint(mouse_pos):
                    current_screen = "menu"
            elif current_screen == "settings":
                if back_button.collidepoint(mouse_pos):
                    print("BACK BUTTON CLICKED")
                    current_screen = "menu"

    viewport = fit_viewport(screen.get_size())
    
    if viewport.size != cached_size:
        scaled_backgrounds = {
            name: pygame.transform.smoothscale(img, viewport.size)
            for name, img in backgrounds.items()
        }
        cached_size = viewport.size
        scaled_panels = {
            name: pygame.transform.smoothscale(img, viewport.size)
            for name, img in panel_images.items()
        }
    screen.fill("black")
    screen.blit(scaled_backgrounds[current_screen], viewport)
    if current_screen == "lobby" and active_panel is not None:
        screen.blit(scaled_panels[active_panel], viewport)
    
    
    pygame.display.flip()
    clock.tick(60)


pygame.quit()
