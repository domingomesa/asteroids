import pygame
from constants import *
from circleshape import CircleShape

class Player(CircleShape): # Player class inherits from CircleShape
    def __init__(self, x, y): # Constructor to initialize the player
        super().__init__(x, y, PLAYER_RADIUS) # Call the parent constructor with position and radius
        self.rotation = 0 # Initialize rotation angle

    def draw(self, screen): # Method to draw the player on the screen
        pygame.draw.polygon(screen, (255, 255, 255), self.triangle(), 2) # Draw a triangle representing the player

    def triangle(self): # Method to calculate the vertices of the triangle representing the player
        forward = pygame.Vector2(0, 1).rotate(self.rotation) # Calculate the forward direction based on the rotation
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5 # Calculate the right direction for the triangle
        a = self.position + forward * self.radius # Calculate the tip of the triangle
        b = self.position - forward * self.radius - right # Calculate the left vertex of the triangle
        c = self.position - forward * self.radius + right # Calculate the right vertex of the triangle
        return [a, b, c] # Return the vertices of the triangle as a list
