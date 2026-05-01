import pygame
import sys
import datetime

from tools import draw_line, draw_circle, draw_eraser, draw_rectangle, draw_text

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 200, 0)

screen.fill(WHITE)

drawing = False
last_pos = None

color = BLACK
radius = 3
tool = "brush"

font = pygame.font.SysFont(None, 24)
text_mode = False
input_text = ""

rect_start = None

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
            elif event.key == pygame.K_2:
                radius = 5
            elif event.key == pygame.K_3:
                radius = 10

            elif event.key == pygame.K_b:
                tool = "brush"

            elif event.key == pygame.K_e:
                tool = "eraser"

            elif event.key == pygame.K_r:
                color = RED

            elif event.key == pygame.K_g:
                color = GREEN

            elif event.key == pygame.K_l:
                color = BLUE

            elif event.key == pygame.K_k:
                color = BLACK

            elif event.key == pygame.K_c:
                screen.fill(WHITE)

            elif event.key == pygame.K_s and pygame.key.get_mods() & pygame.KMOD_CTRL:
                save_image()

            elif event.key == pygame.K_t:
                text_mode = True
                input_text = ""

            elif event.key == pygame.K_q:
                tool = "rectangle"

            if text_mode:
                if event.key == pygame.K_RETURN:
                    draw_text(screen, input_text, pygame.mouse.get_pos(), color, font)
                    text_mode = False
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                elif event.unicode:
                    input_text += event.unicode

        if event.type == pygame.MOUSEBUTTONDOWN:
            drawing = True
            last_pos = event.pos

            if tool == "rectangle":
                rect_start = event.pos

        if event.type == pygame.MOUSEBUTTONUP:
            if tool == "rectangle" and rect_start is not None:
                draw_rectangle(screen, color, rect_start, event.pos, 2)
                rect_start = None

            drawing = False
            last_pos = None

        if event.type == pygame.MOUSEMOTION:
            if drawing:
                if tool == "brush":
                    draw_circle(screen, color, event.pos, radius)

                    if last_pos:
                        draw_line(screen, color, last_pos, event.pos, radius)

                elif tool == "eraser":
                    draw_eraser(screen, event.pos, radius * 3)

                last_pos = event.pos

    pygame.display.flip()