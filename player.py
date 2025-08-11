import pygame
from constants import *
from circleshape import CircleShape
from shot import Shot

# Player class for the Asteroids game
# This class represents the player controlled spaceship in the game.
# It inherits from CircleShape, which provides basic properties like position and radius.
# The player can rotate and move forward or backward based on keyboard input.
# The player is represented as a triangle shape that points in the direction of movement.
class Player(CircleShape):
    def __init__(self, x, y): # Constructor to initialize the player
        super().__init__(x, y, PLAYER_RADIUS) # Call the parent constructor with position and radius
        self.rotation = 0 # Initialize the rotation angle to 0 degrees
        self.timer = 0 # Initialize the shoot timer to 0

    def draw(self, screen): # Method to draw the player on the screen
        pygame.draw.polygon(screen, (255, 255, 255), self.triangle(), 2) # Draw a triangle representing the player

       # self.draw_hitbox(screen, (0, 255, 0)) # Draw the Player hitbox in green

    def triangle(self): # Method to calculate the vertices of the triangle representing the player
        forward = pygame.Vector2(0, 1).rotate(self.rotation) # Calculate the forward direction based on the rotation
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5 # Calculate the right direction for the triangle
        a = self.position + forward * self.radius # Calculate the tip of the triangle
        b = self.position - forward * self.radius - right # Calculate the left vertex of the triangle
        c = self.position - forward * self.radius + right # Calculate the right vertex of the triangle
        return [a, b, c] # Return the vertices of the triangle as a list

    def update(self, dt): # Method to update the player's state
        self.timer -= dt # Decrease the timer by the delta time
        # if self.timer < 0: # If the timer is less than 0, reset it to 0
        #     self.timer = 0
        keys = pygame.key.get_pressed() # Get the current state of all keys

        if keys[pygame.K_LEFT] or keys[pygame.K_a]: # If the 'LEFT' key or 'A' key is pressed
            self.rotate(-dt) # Rotate the player to the left
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: # If the 'RIGHT' key or 'D' key is pressed
            self.rotate(dt) # Rotate the player to the right
        if keys[pygame.K_UP] or keys[pygame.K_w]: # If the 'UP' key or 'W' key is pressed
            self.move(dt) # Move the player forward
        if keys[pygame.K_DOWN] or keys[pygame.K_s]: # If the 'DOWN' key or 'S' key is pressed
            self.move(-dt) # Move the player backward
        if keys[pygame.K_SPACE]: # If the 'SPACE' key is pressed
            self.shoot() # Call the shoot method

    def rotate(self, dt): # Method to rotate the player
        self.rotation += PLAYER_TURN_SPEED * dt # Update the rotation based on the turn speed and delta time

    def move(self, dt): # Method to move the player forward
        forward = pygame.Vector2(0, 1).rotate(self.rotation) # Calculate the forward direction based on the rotation
        self.position += forward * PLAYER_SPEED * dt # Update the position based on the forward direction and speed

    def shoot(self): # Method to shoot a bullet
        if self.timer > 0: # If the timer is greater than 0, do not shoot
            return # Do not shoot yet
        self.timer = PLAYER_SHOOT_COOLDOWN # Set the shoot timer cooldown
        shot = Shot(self.position.x, self.position.y) # Create a new shot
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED # Set the velocity of the shot
