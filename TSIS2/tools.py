import pygame

WHITE = (255, 255, 255)

def draw_line(surface, color, start, end, width):
    pygame.draw.line(surface, color, start, end, width)

def draw_circle(surface, color, position, radius):
    pygame.draw.circle(surface, color, position, radius)

def draw_eraser(surface, position, radius):
    pygame.draw.circle(surface, WHITE, position, radius)

def draw_rectangle(surface, color, start_pos, end_pos, width=2):
    x = min(start_pos[0], end_pos[0])
    y = min(start_pos[1], end_pos[1])
    w = abs(start_pos[0] - end_pos[0])
    h = abs(start_pos[1] - end_pos[1])
    pygame.draw.rect(surface, color, (x, y, w, h), width)

def draw_text(surface, text, position, color, font):
    text_surface = font.render(text, True, color)
    surface.blit(text_surface, position)