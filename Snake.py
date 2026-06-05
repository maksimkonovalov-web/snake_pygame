import random
import pygame

class SnakeGame:    # Pattern
    def __init__(self):   # Automatically called when a new object is created
        
        pygame.init()   # Initialize all internal modules of the Pygame library
                # Self is the address of a specific object in memory
        self.width, self.height = 600, 400   # Window dimensions in pixels (width, height)
        self.block = 20    # Size of one block 
        self.screen = pygame.display.set_mode((self.width, self.height))  # Create the main game window of the specified size
            # Create a Clock object to control the screen refresh rate (FPS)
        self.clock = pygame.time.Clock()  # Speed control
        self.font = pygame.font.SysFont(None, 25)  # Setting the system font (size 25)

        # Game statistics variables
        self.games_played = 1  
        self.high_score = 0    
        self.fps = 10          # Starting game speed
        
        # Control Dictionary
        self.controls = {
            pygame.K_LEFT: (-self.block, 0),  # X decreases
            pygame.K_RIGHT: (self.block, 0),  # X increases
            pygame.K_UP: (0, -self.block),    # Y decreases
            pygame.K_DOWN: (0, self.block)    # Y increases
        }
        
        # Difficulty Level Dictionary
        self.difficulty_levels = {
            pygame.K_1: 5,  
            pygame.K_2: 10,  
            pygame.K_3: 20   
        }
        
        # Call the reset function to set the starting positions
        self.reset_game()

    def reset_game(self):
        self.x, self.y = 300, 200   # Snake's starting coordinates (screen center)
        self.dx, self.dy = 0, 0     # Default motion vectors (0, 0)
        self.snake = [[self.x, self.y]]    # The snake's body is a list of its segment coordinates. For now, this is only the head.
        self.food = [400, 200]      # The first food item always appears at the specified coordinates

    def spawn_food(self):
        # Generates new random coordinates for food
        return [random.randrange(0, self.width, self.block),
                random.randrange(0, self.height, self.block)]

    def handle_events(self):
        for event in pygame.event.get():     # Iterate over all events (clicks, keystrokes) that occurred per frame
            if event.type == pygame.QUIT:    # If the user clicked the window's cross
                return False      # Return False to terminate the main loop
                 
            if event.type == pygame.KEYDOWN:     # If a key was pressed on the keyboard
                if event.key in self.controls:   # Check if the pressed button is in the arrow dictionary
                    new_dx, new_dy = self.controls[event.key]     # Converts the pressed key into a direction of movement
                    # Prohibition of U-turns in the opposite direction (180 degrees)
                    if (self.dx, self.dy) != (-new_dx, -new_dy):
                        self.dx, self.dy = new_dx, new_dy
                        
                if event.key in self.difficulty_levels:    # Check if the pressed button is in the speed dictionary (1, 2, 3)
                    self.fps = self.difficulty_levels[event.key]    # Applying a new speed

        return True    # Return True, the game continues

    def update(self):
        # Calculate the future coordinates of the head: current + motion vector
        head = [self.snake[0][0] + self.dx, self.snake[0][1] + self.dy]

        # Look for matches between the coordinates of the new head and the coordinates of any body segment
        body_collision = list(filter(lambda part: part == head, self.snake))  # Suicide check

        # Losing conditions:
        # Collision detection: check walls and self-collision
        if (head[0] < 0 or head[0] >= self.width or 
            head[1] < 0 or head[1] >= self.height or 
            body_collision):
            
            self.games_played += 1    # Increase the games played counter by 1
            self.reset_game()         # Reset the positions of objects to their starting values
            return                    # We exit the method; there is no need to update the position further.

        self.snake.insert(0, head)    # Place a new head at the beginning of the snake list (take a step forward)

        # If the coordinates of the head coincide with the coordinates of the food
        if head[0] == self.food[0] and head[1] == self.food[1]:
            self.food = self.spawn_food()   # Create new food (we don’t remove the tail, the snake grows)
        else:
            self.snake.pop()   # If the food is not eaten, remove the last element of the list (the end of the tail)

        current_score = len(self.snake) - 1    # Points = snake length - original head
        if current_score > self.high_score:    # If the current score exceeds the record, update the record
            self.high_score = current_score

    def draw(self):
        self.screen.fill((0, 0, 0))    # Clear screen with black background (RGB)

                # Drawing the food (RGB)
        pygame.draw.rect(self.screen, (255, 0, 0), [self.food[0], self.food[1], self.block, self.block])

                # Drawing the snake: iterate over the coordinates of each segment
        for part in self.snake:
                # Draw a green rectangle for each body part
            pygame.draw.rect(self.screen, (0, 255, 0), [part[0], part[1], self.block, self.block])

        # Generate a string with current statistics
        stats_text = f"Score: {len(self.snake)-1} | High: {self.high_score} | Game: {self.games_played} | Speed: {self.fps}"
        text_surface = self.font.render(stats_text, True, (255, 255, 255))   # Create a picture, from white text
        self.screen.blit(text_surface, [10, 10])   # Place the text on the screen at coordinates (10, 10)

        pygame.display.flip()   # Update the full display surface

    def run(self):
        running = True    # Game loop state variable
        while running:
            # 1. Check user input
            running = self.handle_events()
            
            # 2. The logic is updated only if the snake is moving (after the first click)
            if self.dx != 0 or self.dy != 0:
                self.update()
                
            #3. Draw the current state of the game
            self.draw()
            
            #4. Pause to maintain the required number of frames per second
            self.clock.tick(self.fps)
            
        pygame.quit()    # Exit Pygame after exiting the loop (closing the window)

# Run the game
if __name__ == "__main__": 
    game = SnakeGame()
    game.run()
