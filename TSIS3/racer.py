import pygame
import random
import sys
from ui import draw_text
from persistence import save_high_score

class RacerGame:
    def __init__(self, screen, settings, high_score):
        self.screen = screen
        self.settings = settings
        self.high_score = high_score

        self.width = settings["width"]
        self.height = settings["height"]

        self.white = (255, 255, 255)
        self.gray = (60, 60, 60)
        self.red = (220, 0, 0)
        self.blue = (0, 100, 255)
        self.yellow = (255, 220, 0)

        self.font = pygame.font.SysFont("Arial", 28)
        self.clock = pygame.time.Clock()

        self.player = pygame.Rect(175, 500, 50, 80)
        self.enemy = pygame.Rect(random.randint(60, 290), -100, 50, 80)
        self.coin = pygame.Rect(random.randint(60, 310), -200, 30, 30)

        self.player_speed = settings["player_speed"]
        self.enemy_speed = settings["enemy_speed"]
        self.coin_speed = settings["coin_speed"]

        self.score = 0
        self.coins = 0

    def draw_road(self):
        self.screen.fill(self.gray)

        pygame.draw.line(self.screen, self.white, (50, 0), (50, self.height), 5)
        pygame.draw.line(self.screen, self.white, (350, 0), (350, self.height), 5)

        for y in range(0, self.height, 80):
            pygame.draw.rect(self.screen, self.white, (195, y, 10, 40))

    def move_player(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] and self.player.left > 55:
            self.player.x -= self.player_speed

        if keys[pygame.K_RIGHT] and self.player.right < 345:
            self.player.x += self.player_speed

    def move_objects(self):
        self.enemy.y += self.enemy_speed
        self.coin.y += self.coin_speed

        if self.enemy.y > self.height:
            self.enemy.y = -100
            self.enemy.x = random.randint(60, 290)
            self.score += 1

            if self.score % 5 == 0:
                self.enemy_speed += 1

        if self.coin.y > self.height:
            self.coin.y = -200
            self.coin.x = random.randint(60, 310)

    def check_collision(self):
        if self.player.colliderect(self.enemy):
            self.game_over()

        if self.player.colliderect(self.coin):
            self.coins += 1
            self.coin.y = -200
            self.coin.x = random.randint(60, 310)

    def draw_objects(self):
        pygame.draw.rect(self.screen, self.blue, self.player)
        pygame.draw.rect(self.screen, self.red, self.enemy)
        pygame.draw.ellipse(self.screen, self.yellow, self.coin)

    def game_over(self):
        if self.score > self.high_score:
            save_high_score(self.score)

        text = self.font.render("GAME OVER", True, self.red)
        self.screen.blit(text, (120, 270))
        pygame.display.update()
        pygame.time.delay(2000)
        pygame.quit()
        sys.exit()

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            self.move_player()
            self.move_objects()
            self.check_collision()

            self.draw_road()
            self.draw_objects()
            draw_text(self.screen, self.font, self.score, self.coins, self.high_score)

            pygame.display.update()
            self.clock.tick(60)