import pygame
import random
from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape): # Asteroid class for the Asteroids game
    def __init__(self, x, y, radius): # Constructor to initialize the asteroid
        super().__init__(x, y, radius) # Call the parent constructor with position and radius

    def draw(self, screen): # Method to draw the asteroid on the screen
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, 2) # Draw the asteroid as a circle

    def update(self, dt): # Method to update the asteroid's position (forward movement)
        self.position += self.velocity * dt # Update the position based on the velocity and delta time

    def split(self):
        self.kill() # Remove the asteroid

        if self.radius <= ASTEROID_MIN_RADIUS: # If the asteroid is too small, just remove it
            return # Remove the asteroid

        random_angle = random.uniform(20, 50) # Random angle for the new split asteroids
        new_radius = self.radius - ASTEROID_MIN_RADIUS # Calculate the radius for the new asteroids

        v1 = self.velocity.rotate(random_angle) # Rotate the velocity vector by the random angle
        v2 = self.velocity.rotate(-random_angle) # Rotate the velocity vector by the negative random angle

        # Create two new smaller asteroids
        asteroid = Asteroid(self.position.x, self.position.y, new_radius) # Create the first new asteroid
        asteroid.velocity = v1 * 1.2 # Set the velocity of the first new asteroid
        asteroid = Asteroid(self.position.x, self.position.y, new_radius) # Create the second new asteroid
        asteroid.velocity = v2 * 1.2 # Set the velocity of the second new asteroid
