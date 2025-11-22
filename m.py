import pygame

pygame.init()

WIDTH, HEIGHT = 500, 500
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My first game screen")

BG_COLOR = (58, 58, 58)

image = pygame.image.load("My first game screen").convert_alpha()
image = pygame.transform.scale(image, (300, 300))

image_rect = image.get_rect(center=(WIDTH // 2, HEIGHT // 2))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    WINDOW.fill(BG_COLOR)
    WINDOW.blit(image, image_rect)
    pygame.display.update()

pygame.quit()
