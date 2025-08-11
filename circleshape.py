import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):  # Initialize the circle shape
        # we will be using this later
        if hasattr(self, "containers"):  # Check if the sprite belongs to a group
            super().__init__(self.containers)  # Call the parent constructor with the group
        else:
            super().__init__()  # Call the parent constructor without a group

        self.position = pygame.Vector2(x, y)  # Set the position
        self.velocity = pygame.Vector2(0, 0)  # Set the initial velocity
        self.radius = radius  # Set the radius

    def draw(self, screen):
        # sub-classes must override
        pass

   # def draw_hitbox(self, screen, color=(255, 0, 0)):
   #     """Draw the circular hitbox with a colored outline (default: red)"""
   #     pygame.draw.circle(screen, color, self.position, self.radius, 1)

    def update(self, dt):
        # sub-classes must override
        pass

    def check_collision(self, circleshape_object): # Check for collision with another circle shape
        return self.position.distance_to(circleshape_object.position) <= (self.radius + circleshape_object.radius) # Check if this circle shape collides with another circle shape
