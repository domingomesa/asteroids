import pygame
from constants import *
from player import Player
import sys

def main(): # Main function to run the game
    pygame.init() # Initialize Pygame
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) # Create a window with the specified width and height
    clock = pygame.time.Clock() # Create a clock to manage frame rate
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2) # Create a player at the center of the screen

    dt = 0 # Initialize delta time
    pygame.display.set_caption("Asteroids") # Set the window title

    while True: # Main game loop
        # Handle events
        for event in pygame.event.get(): # Loop through all events
            if event.type == pygame.QUIT: # Check if the window is closed
                pygame.quit() # Quit Pygame
                sys.exit() # Exit the program
                return # Exit the game loop

        player.update(dt) # Update the player's state based on input

        screen.fill((0, 0, 0)) # Clear the screen with black color
        player.draw(screen) # Draw the player
        pygame.display.flip() # Update the display

        # Limit frame rate to 60 FPS
        dt = clock.tick(60) / 1000 # Convert milliseconds to seconds

if __name__ == "__main__": # Check if this script is being run directly
    main() # Start the game
