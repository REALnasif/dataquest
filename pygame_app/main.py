import pygame
pygame.init()

screen = pygame.display.set_mode((640, 640))

verycool_img = pygame.image.load("dataquestnotreal.png").convert()

running = True

while running:
 for event in pygame.event.get():
  if event.type == pygame.QUIT:
    running = False

 screen.blit(verycool_img, (0, 0))
 pygame.display.update()

pygame.quit()