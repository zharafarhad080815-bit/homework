#Write a Python program to create a Game screen and add elements like - rectangle and text using the Pygame library.
import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Add Elements to My Screen")
clock = pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    screen.fill((255, 255, 255))  # Fill the screen with white color

    # Draw a rectangle
    pygame.draw.rect(screen, (0, 0, 255), (100, 100, 200, 150))

    # Add text
    font = pygame.font.Font(None, 36)
    text = font.render("Hello Pygame!", True, (0, 0, 0))
    screen.blit(text, (300, 300))

    pygame.display.flip()
    clock.tick(60)
pygame.quit()