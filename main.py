import pygame
pygame.init()

# Breite, Hoehe in Pixel
RESOLUTION = (1024,768)  
screen = pygame.display.set_mode(RESOLUTION)   

#Player
player = pygame.Rect(0, 0, 100, 100)

#Game loop
while True: 
    
    # Event Haendler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

    #Rendern
    screen.fill((255, 255, 255))
    pygame.draw.rect(screen, (0, 255, 255), player)
    pygame.display.flip()