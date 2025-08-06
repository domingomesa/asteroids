import pygame
from circleshape import CircleShape

class Asteroid(CircleShape): # Asteroid class for the Asteroids game
    def __init__(self, x, y, radius): # Constructor to initialize the asteroid
        super().__init__(x, y, radius) # Call the parent constructor with position and radius
    
    def draw(self, screen): # Method to draw the asteroid on the screen
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, 2) # Draw the asteroid as a circle

    def update(self, dt): # Method to update the asteroid's position (forward movement)
        self.position += self.velocity * dt # Update the position based on the velocity and delta time
