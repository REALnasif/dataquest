import pygame
 
pygame.init() 

screen = pygame.display.set_mode((640, 640))

verycool_img = pygame.image.load('verycool.png').convert()

running = True 
x = 0


while running: 
     
     screen.blit(verycool_img,(x,30))
     
     x += 1 

    for event in pygame.event.get():
        if event.type == pygame.QUIT: 
            running = False 
    
    pygame.display.flip()

pygame.quit()