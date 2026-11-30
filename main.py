import pygame 

pygame.init() 

screen = pygame.display.set_mode((800,600))

pygame.display.set_caption("Dinossauro Runner")

running = True
clock = pygame.time.Clock()

#Variáveis do Dinossauro -------------
dino_x = 100
dino_y = 500
dino_width = 50
dino_height = 50
dino_color = (0,255,0) 
velocity_y = 0

#Loop Principal -----------------
while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False #Fecha o Programa
        
        #Movimento do Personagem
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                dino_x += 50 
            if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                dino_x -= 50
            if event.key == pygame.K_SPACE or event.key == pygame.K_w and dino_y == 500 :
                velocity_y = -15

    velocity_y += 0.6 
    dino_y += velocity_y

    if dino_y >= 500:
        dino_y = 500
        velocity_y = 0
    
    # DESENHO NA TELA  
    screen.fill((0,0,0))
    pygame.draw.rect(screen, dino_color,(dino_x,dino_y, dino_width,dino_height))
    pygame.display.flip()
    




