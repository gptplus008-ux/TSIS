import pygame

def draw_text(screen, font, score, coins, high_score):
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    coins_text = font.render(f"Coins: {coins}", True, (255, 255, 255))
    high_text = font.render(f"High: {high_score}", True, (255, 255, 255))

    screen.blit(score_text, (10, 10))
    screen.blit(coins_text, (10, 45))
    screen.blit(high_text, (10, 80))