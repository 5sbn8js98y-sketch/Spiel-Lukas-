import pygame
pygame.init()

# Breite, Hoehe in Pixel
RESOLUTION = WIDTH, HEIGHT =  (1024, 768) 
screen = pygame.display.set_mode(RESOLUTION)   

#Player
w, h = 200, 200
player = pygame.Rect(WIDTH//2-w//2, HEIGHT//2-h//2, w, h)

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