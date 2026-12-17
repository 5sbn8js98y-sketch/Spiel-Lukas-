import pygame

pygame.init()

RESOLUTION = (1024,768)  # Breite, Hoehe in Pixel

fenster = pygame.display.set_mode(RESOLUTION)   

while True: 
    # 1. Ereignisse: Wurde das Fenster geschlossen?
    for ereignis in pygame.event.get():
        if ereignis.type == pygame.QUIT:
            exit()