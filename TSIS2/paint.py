import pygame
import sys
import datetime

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

screen.fill(WHITE)

drawing = False
last_pos = None
color = BLACK
radius = 2

font = pygame.font.SysFont(None, 24)
text_mode = False
input_text = ""

def draw_line(surface, start, end, width):
    pygame.draw.line(surface, color, start, end, width)

def save_image():
    filename = datetime.datetime.now().strftime("%Y%m%d_%H%M%S.png")
    pygame.image.save(screen, filename)
    print("Saved:", filename)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                radius = 2
            if event.key == pygame.K_2:
                radius = 5
            if event.key == pygame.K_3:
                radius = 10
            if event.key == pygame.K_s and pygame.key.get_mods() & pygame.KMOD_CTRL:
                save_image()
            if event.key == pygame.K_t:
                text_mode = True
                input_text = ""
            if text_mode:
                if event.key == pygame.K_RETURN:
                    text_surface = font.render(input_text, True, color)
                    screen.blit(text_surface, pygame.mouse.get_pos())
                    text_mode = False
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                else:
                    input_text += event.unicode

        if event.type == pygame.MOUSEBUTTONDOWN:
            drawing = True
            last_pos = event.pos

        if event.type == pygame.MOUSEBUTTONUP:
            drawing = False
            last_pos = None

        if event.type == pygame.MOUSEMOTION:
            if drawing:
                pygame.draw.circle(screen, color, event.pos, radius)
                if last_pos:
                    draw_line(screen, last_pos, event.pos, radius)
                last_pos = event.pos

    pygame.display.flip()