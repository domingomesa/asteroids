import pygame
from circleshape import CircleShape
from constants import *

class Shot(CircleShape): # Shot class for the Asteroids game
    def __init__(self, x, y): # Constructor to initialize the shot
        super().__init__(x, y, SHOT_RADIUS) # Call the parent constructor with position and radius

    def draw(self, screen): # Method to draw the shot on the screen
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, 2) # Draw the shot as a circle

    def update(self, dt): # Method to update the shot's position (forward movement)
        self.position += self.velocity * dt # Update the position based on the velocity and delta time
