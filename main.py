import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird Clone")

# Colors
WHITE = (255, 255, 255)
BLUE = (135, 206, 235)
GREEN = (0, 200, 0)
RED = (255, 0, 0)

# Bird settings
bird_y = HEIGHT // 2
bird_x = 50
bird_radius = 15
bird_velocity = 0
gravity = 0.5
jump_strength = -8

# Pipe settings
pipe_width = 60
pipe_gap = 150
pipe_velocity = -4
pipes = []

# Score
score = 0
font = pygame.font.SysFont("Arial", 30)

# Game loop
clock = pygame.time.Clock()
running = True
game_over = False

def create_pipe():
    gap_y = random.randint(100, 400)
    return {
        "x": WIDTH,
        "top_height": gap_y - pipe_gap // 2,
        "bottom_y": gap_y + pipe_gap // 2
    }

# Initial pipe
pipes.append(create_pipe())

while running:
    screen.fill(BLUE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                bird_velocity = jump_strength
            if event.key == pygame.K_r and game_over:
                # Reset game
                bird_y = HEIGHT // 2
                bird_velocity = 0
                pipes = [create_pipe()]
                score = 0
                game_over = False

    if not game_over:
        # Apply gravity
        bird_velocity += gravity
        bird_y += bird_velocity

        # Move pipes
        for pipe in pipes:
            pipe["x"] += pipe_velocity

        # Add new pipes
        if pipes[-1]["x"] < WIDTH - 200:
            pipes.append(create_pipe())

        # Remove off-screen pipes
        pipes = [pipe for pipe in pipes if pipe["x"] + pipe_width > 0]

        # Check for collisions
        for pipe in pipes:
            if bird_x + bird_radius > pipe["x"] and bird_x - bird_radius < pipe["x"] + pipe_width:
                if bird_y - bird_radius < pipe["top_height"] or bird_y + bird_radius > pipe["bottom_y"]:
                    game_over = True

        # Check for boundaries
        if bird_y > HEIGHT or bird_y < 0:
            game_over = True

        # Update score
        for pipe in pipes:
            if pipe["x"] + pipe_width == bird_x:
                score += 1

    # Draw pipes
    for pipe in pipes:
        pygame.draw.rect(screen, GREEN, (pipe["x"], 0, pipe_width, pipe["top_height"]))
        pygame.draw.rect(screen, GREEN, (pipe["x"], pipe["bottom_y"], pipe_width, HEIGHT - pipe["bottom_y"]))

    # Draw bird
    pygame.draw.circle(screen, WHITE, (bird_x, int(bird_y)), bird_radius)

    # Display score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    # Game over screen
    if game_over:
        over_text = font.render("Game Over! Press R to Restart", True, RED)
        screen.blit(over_text, (WIDTH // 2 - over_text.get_width() // 2, HEIGHT // 2))

    pygame.display.update()
    clock.tick(30)

pygame.quit()
sys.exit()
