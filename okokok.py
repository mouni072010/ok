import pygame


SCREEN_WIDTH, SCREEN_HEIGHT = 600, 400
FPS = 60

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Rectangle and Text Example")


clock = pygame.time.Clock()

BLACK = (0, 0, 0)
BLUE = (0, 128, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
WHITE = (255, 255, 255)


font = pygame.font.SysFont("Arial", 36)


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    
    screen.fill(BLACK) 

    pygame.draw.rect(screen, BLUE, pygame.Rect(50, 50, 100, 60))
    pygame.draw.rect(screen, RED, pygame.Rect(200, 100, 150, 80))
    pygame.draw.rect(screen, GREEN, pygame.Rect(400, 200, 120, 50))

   
    text_surface = font.render("Hello Pygame!", True, WHITE)  
    screen.blit(text_surface, (150, 300))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
