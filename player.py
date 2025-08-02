import pygame
from constants import *
from circleshape import CircleShape

# Player class for the Asteroids game
# This class represents the player controlled spaceship in the game.
# It inherits from CircleShape, which provides basic properties like position and radius.
# The player can rotate and move forward or backward based on keyboard input.
# The player is represented as a triangle shape that points in the direction of movement.
class Player(CircleShape):
    def __init__(self, x, y): # Constructor to initialize the player
        super().__init__(x, y, PLAYER_RADIUS) # Call the parent constructor with position and radius
        self.rotation = 0 # Initialize the rotation angle to 0 degrees

    def draw(self, screen): # Method to draw the player on the screen
        pygame.draw.polygon(screen, (255, 255, 255), self.triangle(), 2) # Draw a triangle representing the player

    def triangle(self): # Method to calculate the vertices of the triangle representing the player
        forward = pygame.Vector2(0, 1).rotate(self.rotation) # Calculate the forward direction based on the rotation
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5 # Calculate the right direction for the triangle
        a = self.position + forward * self.radius # Calculate the tip of the triangle
        b = self.position - forward * self.radius - right # Calculate the left vertex of the triangle
        c = self.position - forward * self.radius + right # Calculate the right vertex of the triangle
        return [a, b, c] # Return the vertices of the triangle as a list

    def update(self, dt): # Method to update the player's state
        keys = pygame.key.get_pressed() # Get the current state of all keys

        if keys[pygame.K_LEFT] or keys[pygame.K_a]: # If the 'LEFT' key or 'A' key is pressed
            self.rotate(-dt) # Rotate the player to the left
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: # If the 'RIGHT' key or 'D' key is pressed
            self.rotate(dt) # Rotate the player to the right
        if keys[pygame.K_UP] or keys[pygame.K_w]: # If the 'UP' key or 'W' key is pressed
            self.move(dt) # Move the player forward
        if keys[pygame.K_DOWN] or keys[pygame.K_s]: # If the 'DOWN' key or 'S' key is pressed
            self.move(-dt) # Move the player backward

    def rotate(self, dt): # Method to rotate the player
        self.rotation += PLAYER_TURN_SPEED * dt # Update the rotation based on the turn speed and delta time

    def move(self, dt): # Method to move the player forward
        forward = pygame.Vector2(0, 1).rotate(self.rotation) # Calculate the forward direction based on the rotation
        self.position += forward * PLAYER_SPEED * dt # Update the position based on the forward direction and speed
