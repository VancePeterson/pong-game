"""
Paddle Class
Handles paddle movement, rendering, and collision detection.
"""

import pygame
from src.constants import *

class Paddle:
    def __init__(self, x, y, is_player=True):
        self.x = x
        self.y = y
        self.width = PADDLE_WIDTH
        self.height = PADDLE_HEIGHT
        self.speed = PADDLE_SPEED
        self.is_player = is_player
        
        # For smooth movement
        self.velocity_y = 0
        self.target_y = y
        
        # Create rectangle for collision detection
        self.rect = pygame.Rect(x, y, self.width, self.height)
    
    def update(self, dt, keys=None):
        """Update paddle position."""
        if self.is_player and keys:
            # Player input
            self.velocity_y = 0
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                self.velocity_y = -self.speed
            if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                self.velocity_y = self.speed
            
            # Update position
            self.y += self.velocity_y * dt
        else:
            # AI movement - smooth interpolation to target
            if abs(self.target_y - self.y) > 2:
                direction = 1 if self.target_y > self.y else -1
                self.velocity_y = direction * self.speed
                self.y += self.velocity_y * dt
            else:
                self.y = self.target_y
                self.velocity_y = 0
        
        # Keep paddle on screen
        self.y = max(0, min(self.y, WINDOW_HEIGHT - self.height))
        
        # Update collision rectangle
        self.rect.y = self.y
    
    def set_target_y(self, target_y):
        """Set target Y position for AI paddle."""
        self.target_y = max(0, min(target_y, WINDOW_HEIGHT - self.height))
    
    def render(self, screen):
        """Render the paddle."""
        pygame.draw.rect(screen, WHITE, self.rect)
        
        # Add a subtle border effect
        pygame.draw.rect(screen, GRAY, self.rect, 2)
    
    def get_center_y(self):
        """Get the center Y coordinate of the paddle."""
        return self.y + self.height // 2
    
    def get_rect(self):
        """Get the collision rectangle."""
        return self.rect