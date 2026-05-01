import pygame
import random
import sys
from db import save_user

class SnakeGame:
    def __init__(self, username, score, level, settings):
        pygame.init()

        self.username = username
        self.score = score
        self.level = level

        self.width = settings["width"]
        self.height = settings["height"]
        self.cell = settings["cell"]
        self.start_speed = settings["start_speed"]

        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Snake Game")

        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 24)

        self.black = (0, 0, 0)
        self.green = (0, 200, 0)
        self.red = (220, 0, 0)
        self.white = (255, 255, 255)

        self.snake = [(100, 100), (80, 100), (60, 100)]
        self.direction = "RIGHT"
        self.next_direction = "RIGHT"

        self.food = self.create_food()

    def create_food(self):
        x = random.randrange(0, self.width, self.cell)
        y = random.randrange(0, self.height, self.cell)
        return (x, y)

    def handle_keys(self, event):
        if event.key == pygame.K_UP and self.direction != "DOWN":
            self.next_direction = "UP"
        elif event.key == pygame.K_DOWN and self.direction != "UP":
            self.next_direction = "DOWN"
        elif event.key == pygame.K_LEFT and self.direction != "RIGHT":
            self.next_direction = "LEFT"
        elif event.key == pygame.K_RIGHT and self.direction != "LEFT":
            self.next_direction = "RIGHT"

    def move(self):
        self.direction = self.next_direction

        head_x, head_y = self.snake[0]

        if self.direction == "UP":
            head_y -= self.cell
        elif self.direction == "DOWN":
            head_y += self.cell
        elif self.direction == "LEFT":
            head_x -= self.cell
        elif self.direction == "RIGHT":
            head_x += self.cell

        new_head = (head_x, head_y)
        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 1

            if self.score % 5 == 0:
                self.level += 1

            self.food = self.create_food()
        else:
            self.snake.pop()

    def check_game_over(self):
        head = self.snake[0]

        if head[0] < 0 or head[0] >= self.width:
            return True

        if head[1] < 0 or head[1] >= self.height:
            return True

        if head in self.snake[1:]:
            return True

        return False

    def draw(self):
        self.screen.fill(self.black)

        for part in self.snake:
            pygame.draw.rect(
                self.screen,
                self.green,
                (part[0], part[1], self.cell, self.cell)
            )

        pygame.draw.rect(
            self.screen,
            self.red,
            (self.food[0], self.food[1], self.cell, self.cell)
        )

        text = self.font.render(
            f"User: {self.username}  Score: {self.score}  Level: {self.level}",
            True,
            self.white
        )
        self.screen.blit(text, (10, 10))

        pygame.display.update()

    def save_and_exit(self):
        save_user(self.username, self.score, self.level)
        pygame.quit()
        sys.exit()

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.save_and_exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_p:
                        self.save_and_exit()
                    else:
                        self.handle_keys(event)

            self.move()

            if self.check_game_over():
                self.save_and_exit()

            self.draw()
            self.clock.tick(self.start_speed + self.level)