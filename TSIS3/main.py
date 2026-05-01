import pygame
from persistence import load_settings, load_high_score
from racer import RacerGame

pygame.init()

settings = load_settings()
high_score = load_high_score()

screen = pygame.display.set_mode((settings["width"], settings["height"]))
pygame.display.set_caption("Racer Game")

game = RacerGame(screen, settings, high_score)
game.run()