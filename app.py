import pygame
from game import gameWindow, GRAY, WHITE, rect1, rect2, ball
import random

pygame.display.set_caption("Py Pong")

font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None, 24)
score_p1 = 0
score_p2 = 0
WINNING_SCORE = 10
game_over = False

# paddle
paddle_speed = 2

exit_game = False
paused = False
clock = pygame.time.Clock()

def reset_game():
    ball.center = (gameWindow.get_width() // 2, gameWindow.get_height() // 2)
    return 3 * random.choice((1, -1)), 3 * random.choice((1, -1))

ball_speed_x, ball_speed_y = reset_game()

while exit_game == False and not game_over:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit_game = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                paused = not paused
    
    gameWindow.fill(GRAY)
    pygame.draw.line(gameWindow, WHITE, (10, 0), (10, gameWindow.get_height()), 1)
    pygame.draw.line(gameWindow, WHITE, (490, 0), (490, gameWindow.get_height()), 1)
    for y in range(0, gameWindow.get_height(), 20):
        pygame.draw.line(gameWindow, WHITE, (250, y), (250, y + 10), 1)
    pygame.draw.rect(gameWindow, WHITE, rect1)
    pygame.draw.rect(gameWindow, WHITE, rect2)
    
    if paused:
        pause_text = font.render("PAUSED", True, WHITE)
        text_rect = pause_text.get_rect()
        text_rect.center = (gameWindow.get_width() // 2, gameWindow.get_height() // 2)
        gameWindow.blit(pause_text, text_rect)
        pygame.display.flip()
        continue
    
    score_text = font.render(f"P1: {score_p1} P2: {score_p2}", True, WHITE)
    text_rect = score_text.get_rect()
    text_rect.centerx = gameWindow.get_width() // 2
    text_rect.top = 10
    gameWindow.blit(score_text, text_rect)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and rect1.top > 0:
        rect1.y -= paddle_speed
    if keys[pygame.K_s] and rect1.bottom < gameWindow.get_height():
        rect1.y += paddle_speed
    if keys[pygame.K_UP] and rect2.top > 0:
        rect2.y -= paddle_speed
    if keys[pygame.K_DOWN] and rect2.bottom < gameWindow.get_height():
        rect2.y += paddle_speed
    ball.x += ball_speed_x
    ball.y += ball_speed_y
    if ball.top <= 0 or ball.bottom >= gameWindow.get_height():
        ball_speed_y *= -1
    if ball.colliderect(rect1) and ball_speed_x < 0:
        ball_speed_x *= -1
        ball.left = rect1.right
    if ball.colliderect(rect2) and ball_speed_x > 0:
        ball_speed_x *= -1
        ball.right = rect2.left
    if ball.left <= 0:
        score_p2 += 1
        ball_speed_x, ball_speed_y = reset_game()
    if ball.right >= gameWindow.get_width():
        score_p1 += 1
        ball_speed_x, ball_speed_y = reset_game()

    if score_p1 >= WINNING_SCORE:
        game_over = True
        winner_text = small_font.render("P1 Wins! Press R to restart", True, WHITE)
    elif score_p2 >= WINNING_SCORE:
        game_over = True
        winner_text = small_font.render("P2 Wins! Press R to restart", True, WHITE)

    if game_over:
        text_rect = winner_text.get_rect()
        text_rect.center = (gameWindow.get_width() // 2, gameWindow.get_height() // 2)
        gameWindow.blit(winner_text, text_rect)
    else:
        pygame.draw.circle(gameWindow, WHITE, ball.center, 10)

    clock.tick(60)
    pygame.display.flip()

while game_over:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit_game = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                score_p1 = 0
                score_p2 = 0
                game_over = False
                ball_speed_x, ball_speed_y = reset_game()
    
    clock.tick(60)
    pygame.display.flip()

pygame.display.quit()
pygame.quit()