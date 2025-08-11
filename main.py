import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main(): # Main function to run the game
    pygame.init() # Initialize Pygame
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) # Create a window with the specified width and height
    clock = pygame.time.Clock() # Create a clock to manage frame rate

    updateable = pygame.sprite.Group() # Create a group for updateable objects
    drawable = pygame.sprite.Group() # Create a group for drawable objects
    asteroids = pygame.sprite.Group() # Create a group for asteroids
    shots = pygame.sprite.Group() # Create a group for shots

    Asteroid.containers = (asteroids, updateable, drawable) # Set the containers for the Asteroid class
    AsteroidField.containers = updateable # Set the containers for the AsteroidField class
    asteroidfield = AsteroidField() # Create an asteroid field

    Shot.containers = (shots, updateable, drawable) # Set the containers for the Shot class

    Player.containers = (updateable, drawable) # Set the containers for the Player class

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

        updateable.update(dt) # Update the player's state based on input

        for asteroid in asteroids: # Loop through all asteroids
            if player.check_collision(asteroid): # Check for collisions with the player
                print("Game Over!") # Print game over message
                pygame.quit() # Quit Pygame
                sys.exit() # Exit the program
            for shot in shots: # Loop through all shots
                if shot.check_collision(asteroid): # Check for collisions between shots and asteroids
                    shot.kill() # Remove the shot
                    asteroid.split() # Split the asteroid
                    break # Stop checking other shots

        screen.fill((0, 0, 0)) # Clear the screen with black color

        for each in drawable: # Loop through all drawable players
            each.draw(screen) # Draw each player on the screen

        pygame.display.flip() # Update the display

        # Cap the frame rate and calculate delta time
        dt = clock.tick(60) / 1000 # Limit to 60 FPS and get delta time in seconds

if __name__ == "__main__": # Check if this script is being run directly
    main() # Start the game
