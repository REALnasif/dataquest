import pygame

pygame.init()

f = pygame.font.get_default_font

info = pygame.display.Info()

DESIGN_WIDTH, DESIGN_HEIGHT = 1920, 1080
window_scale = min(
    info.current_w * 0.9 / DESIGN_WIDTH,
    info.current_h * 0.85 / DESIGN_HEIGHT,
    1
)

WIDTH = int(DESIGN_WIDTH * window_scale)
HEIGHT = int(DESIGN_HEIGHT * window_scale)

screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("Data Quest")
clock = pygame.time.Clock()

def fit_viewport(window_size):
    width, height = window_size
    scale = min(width / DESIGN_WIDTH, height / DESIGN_HEIGHT)
    viewport = pygame.Rect(
        0,
        0,
        max(1, int(DESIGN_WIDTH * scale)),
        max(1, int(DESIGN_HEIGHT * scale))
    )
    viewport.center = (width // 2, height // 2)
    return viewport

menu_img = pygame.image.load("menu.png").convert()
lobby_img = pygame.image.load("lobby.png").convert()
settings_img = pygame.image.load("Settings.png").convert()
check_img = pygame.image.load("check.png").convert_alpha()
map1_img = pygame.image.load("map1.png").convert_alpha()
map2_img = pygame.image.load("map2.png").convert_alpha()
map1r1_img = pygame.image.load("map1r1.png").convert_alpha()
playerCharacter = pygame.image.load("noob.png").convert_alpha()
playerCharacter = pygame.transform.scale(playerCharacter, (180, 180))
playerRect = playerCharacter.get_rect(center=(960, 540))
player_speed = 7

panel_images = {
    "inventory": pygame.image.load("inventory.png").convert_alpha(),
    "skills": pygame.image.load("invSkillPoint.png").convert_alpha(),
    "playMenu": pygame.image.load("dungeon menu.png").convert_alpha(),
}

play_button = pygame.Rect(730, 575, 420, 135)
settings_button = pygame.Rect(730, 730, 420, 140)
exit_button = pygame.Rect(730, 905, 420, 140)
back_button = pygame.Rect(100, 50, 300, 500)
lobby_back_button = pygame.Rect(27, 21, 365, 150)
backpack_button = pygame.Rect(1735, 742, 153, 151)
inventory_tab = pygame.Rect(45, 110, 55, 442)
skills_tab = pygame.Rect(45, 553, 55, 413)
panel_close_button = pygame.Rect(1735, 49, 131, 118)
create_button = pygame.Rect(1470, 900, 420, 140)
exit_create_button = pygame.Rect(1240, 130, 121, 100)
easy_button = pygame.Rect(930, 370, 100, 90)
medium_button = pygame.Rect(930, 490, 100, 90)
hard_button = pygame.Rect(930, 610, 100, 90) 
enter_button = pygame.Rect(800, 880, 270, 90)
map1_button = pygame.Rect(535, 160, 320, 70)
map1selected_button = pygame.Rect(790, 220, 100, 70)
map2_button = pygame.Rect(535, 440, 320, 60)
map2selected_button = pygame.Rect(790, 500, 100, 70)
roomAdvance = pygame.Rect(830,20, 180, 130)
#pygame.draw.rect(map1_img,(255,0,0),(830,20, 180, 180))

panel_images["skills"].blit(
    panel_images["inventory"],
    panel_close_button,
    panel_close_button
)

current_screen = "menu"
active_panel = None
easy_selected = False
medium_selected = False
hard_selected = False
map1_selected = False
map2_selected = False

backgrounds = {
    "menu": menu_img,
    "lobby": lobby_img,
    "settings": settings_img,
    "map1": map1_img,
    "map2": map2_img,
    "map1r1": map1r1_img
}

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

            mouse_pos = (
                (event.pos[0] - viewport.x) * DESIGN_WIDTH / viewport.width,
                (event.pos[1] - viewport.y) * DESIGN_HEIGHT / viewport.height
            )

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

                if active_panel is not None:
                
                    if panel_close_button.collidepoint(mouse_pos):
                        active_panel = None

                    elif exit_create_button.collidepoint(mouse_pos):
                        active_panel = None

                    elif active_panel == "playMenu" and easy_button.collidepoint(mouse_pos):
                        easy_selected = True
                        medium_selected = False
                        hard_selected = False 

                    elif active_panel == "playMenu" and medium_button.collidepoint(mouse_pos):
                        medium_selected = True
                        easy_selected = False
                        hard_selected = False

                    elif active_panel == "playMenu" and hard_button.collidepoint(mouse_pos):
                        hard_selected = True
                        easy_selected = False
                        medium_selected = False
                    if map1_button.collidepoint(mouse_pos):
                        map1_selected = True    
                    if map2_button.collidepoint(mouse_pos):
                        map2_selected = True    
                    if active_panel == "playMenu" and (easy_selected or medium_selected or hard_selected) and enter_button.collidepoint(mouse_pos) and map1_selected:
                        current_screen = "map1"

                    if active_panel == "playMenu" and (easy_selected or medium_selected or hard_selected) and enter_button.collidepoint(mouse_pos) and map2_selected:
                        current_screen = "map2"

                    elif inventory_tab.collidepoint(mouse_pos):
                        active_panel = "inventory"

                    elif skills_tab.collidepoint(mouse_pos):
                        active_panel = "skills"

                elif backpack_button.collidepoint(mouse_pos):
                    active_panel = "inventory"

                elif lobby_back_button.collidepoint(mouse_pos):
                    current_screen = "menu"

                elif create_button.collidepoint(mouse_pos):
                    active_panel = "playMenu"

            elif current_screen == "settings":

                if back_button.collidepoint(mouse_pos):
                    print("BACK BUTTON CLICKED")
                    current_screen = "menu"


    keys = pygame.key.get_pressed()

    if current_screen == "lobby" or current_screen == "map1"or current_screen == "map2" or current_screen == "map1r1": #and active_panel is None:
        if keys[pygame.K_w]:
            playerRect.y -= player_speed
        if keys[pygame.K_s]:
            playerRect.y += player_speed
        if keys[pygame.K_a]:
            playerRect.x -= player_speed
        if keys[pygame.K_d]:
            playerRect.x += player_speed

    if current_screen == "map1":
      # playerRect.topleft = (800, 900)
       if playerRect.colliderect(roomAdvance):
          current_screen = "map1r1"
          playerRect.topleft = (800, 900)        

    viewport = fit_viewport(screen.get_size())

    if viewport.size != cached_size:
        scaled_backgrounds = {
            name: pygame.transform.smoothscale(img, viewport.size)
            for name, img in backgrounds.items()
        }

        scaled_panels = {
            name: pygame.transform.smoothscale(img, viewport.size)
            for name, img in panel_images.items()
        }

        cached_size = viewport.size

    screen.fill("black")

    screen.blit(scaled_backgrounds[current_screen], viewport)

    if current_screen == "lobby" or current_screen == "map1"or current_screen == "map2" or current_screen == "map1r1":
        scale = viewport.width / DESIGN_WIDTH
    
        screen_x = viewport.x + int(playerRect.x * scale)
        screen_y = viewport.y + int(playerRect.y * scale)
        screen.blit(playerCharacter, (screen_x, screen_y))
        

    if current_screen == "lobby" and active_panel is not None:
        screen.blit(scaled_panels[active_panel], viewport)

        if active_panel == "playMenu" and easy_selected:
            scale_x = viewport.width / DESIGN_WIDTH
            scale_y = viewport.height / DESIGN_HEIGHT

            check_width = max(1, int(easy_button.width * scale_x))
            check_height = max(1, int(easy_button.height * scale_y))

            scaled_check_img = pygame.transform.smoothscale(
                check_img,
                (check_width, check_height)
            )

            check_x = viewport.x + int(easy_button.x * scale_x)
            check_y = viewport.y + int(easy_button.y * scale_y)

            screen.blit(scaled_check_img, (check_x, check_y))
        if active_panel == "playMenu" and medium_selected:
            scale_x = viewport.width / DESIGN_WIDTH
            scale_y = viewport.height / DESIGN_HEIGHT

            check_width = max(1, int(medium_button.width * scale_x))
            check_height = max(1, int(medium_button.height * scale_y))

            scaled_check_img = pygame.transform.smoothscale(
                check_img,
                (check_width, check_height)
            )

            check_x = viewport.x + int(medium_button.x * scale_x)
            check_y = viewport.y + int(medium_button.y * scale_y)

            screen.blit(scaled_check_img, (check_x, check_y))            
        if active_panel == "playMenu" and hard_selected:
            scale_x = viewport.width / DESIGN_WIDTH
            scale_y = viewport.height / DESIGN_HEIGHT

            check_width = max(1, int(medium_button.width * scale_x))
            check_height = max(1, int(medium_button.height * scale_y))

            scaled_check_img = pygame.transform.smoothscale(
                check_img,
                (check_width, check_height)
            )

            check_x = viewport.x + int(hard_button.x * scale_x)
            check_y = viewport.y + int(hard_button.y * scale_y)

            screen.blit(scaled_check_img, (check_x, check_y))

        if active_panel == "playMenu" and map1_selected:
            scale_x = viewport.width / DESIGN_WIDTH
            scale_y = viewport.height / DESIGN_HEIGHT

            check_width = max(1, int(map1selected_button.width * scale_x))
            check_height = max(1, int(map1selected_button.height * scale_y))

            scaled_check_img = pygame.transform.smoothscale(
                check_img,
                (check_width, check_height)
            )

            check_x = viewport.x + int(map1selected_button.x * scale_x)
            check_y = viewport.y + int(map1selected_button.y * scale_y)

            screen.blit(scaled_check_img, (check_x, check_y))
        if active_panel == "playMenu" and map2_selected:
            scale_x = viewport.width / DESIGN_WIDTH
            scale_y = viewport.height / DESIGN_HEIGHT

            check_width = max(1, int(map2selected_button.width * scale_x))
            check_height = max(1, int(map2selected_button.height * scale_y))

            scaled_check_img = pygame.transform.smoothscale(
                check_img,
                (check_width, check_height)
            )

            check_x = viewport.x + int(map2selected_button.x * scale_x)
            check_y = viewport.y + int(map2selected_button.y * scale_y)

            screen.blit(scaled_check_img, (check_x, check_y))                        

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

