import pygame 

pygame.init() 

screen = pygame.display.set_mode((800,600))

pygame.display.set_caption("Dinossauro Runner")

running = True
clock = pygame.time.Clock()

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False




