import random
import pygame

# 1. INITIALIZATION AND DISPLAY SETTINGS
pygame.init()
size = (600, 400)  # Window dimensions (width, height)
screen = pygame.display.set_mode(size)
clock = pygame.time.Clock()  # Used to control frame rate
font = pygame.font.SysFont(None, 25)

# 2. GAME STATISTICS VARIABLES
high_score = 0
games_played = 1

# 3. SNAKE AND WORLD SETTINGS
block = 20           # Size of a single grid cell
x, y = 300, 200      # Starting position
dx, dy = 0, 0        # Movement velocity
snake = [[x, y]]     # Snake represented as a list of coordinates
food = [400, 200]    # Initial food position


# MAIN GAME LOOP:
running = True
while running:
    # 1: EVENT HANDLING (Keyboard inputs)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT and dx == 0:  dx, dy = -block, 0
            if event.key == pygame.K_RIGHT and dx == 0: dx, dy = block, 0
            if event.key == pygame.K_UP and dy == 0:    dx, dy = 0, -block
            if event.key == pygame.K_DOWN and dy == 0:  dx, dy = 0, block


    # 2: MOVEMENT AND COLLISION LOGIC
    if dx != 0 or dy != 0:                # Only update position if a movement key was pressed
        head = [snake[0][0] + dx, snake[0][1] + dy]   # Calculate the new head position


                # Collision detection: check walls and self-collision
        if head[0] < 0 or head[0] >= 600 or head[1] < 0 or head[1] >= 400 or head in snake:
            snake = [[300, 200]]
            dx, dy = 0, 0
            games_played += 1
            continue


        snake.insert(0, head)       # Move forward by adding the new head
        
                # Check if food is eaten
        if head[0] == food[0] and head[1] == food[1]:
            food = [random.randrange(0, 600, block), random.randrange(0, 400, block)]
        else:
            snake.pop()


    # 3: SCORE CALCULATION
        # Update scores
    score = len(snake) - 1
    if score > high_score:
        high_score = score


    # 4: RENDERING
    screen.fill((0, 0, 0))      # Clear screen with black background

            # Draw food (Red) and snake segments (Green)
    pygame.draw.rect(screen, (255, 0, 0), [food[0], food[1], block, block])
    for part in snake:
        pygame.draw.rect(screen, (0, 255, 0), [part[0], part[1], block, block])

            # Display text statistics
    stats_text = "Score: " + str(score) + "   |   High Score: " + str(high_score) + "   |   Game: " + str(games_played)
    text_surface = font.render(stats_text, True, (255, 255, 255))
    screen.blit(text_surface, [10, 10])

    # 5: DISPLAY UPDATE AND TIMING
    pygame.display.flip()       # Update the full display surface
    clock.tick(10)              # Cap the loop at 10 FPS (Sets game speed)

pygame.quit()
