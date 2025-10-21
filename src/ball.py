"""
Ball Class
Handles ball physics, movement, and collision detection.
"""

import pygame
import random
import math
from src.constants import *

class Ball:
    def __init__(self):
        self.size = BALL_SIZE
        self.reset()
    
    def reset(self):
        """Reset ball to center with random direction."""
        self.x = WINDOW_WIDTH // 2 - self.size // 2
        self.y = WINDOW_HEIGHT // 2 - self.size // 2
        self.speed = BALL_SPEED
        
        # Random angle between -45 and 45 degrees, or 135 and 225 degrees
        angle_ranges = [(-45, 45), (135, 225)]
        angle_range = random.choice(angle_ranges)
        angle = random.uniform(angle_range[0], angle_range[1])
        angle_rad = math.radians(angle)
        
        self.velocity_x = self.speed * math.cos(angle_rad)
        self.velocity_y = self.speed * math.sin(angle_rad)
        
        # Create rectangle for collision detection
        self.rect = pygame.Rect(self.x, self.y, self.size, self.size)
    
    def update(self, dt):
        """Update ball position."""
        self.x += self.velocity_x * dt
        self.y += self.velocity_y * dt
        
        # Update collision rectangle
        self.rect.x = self.x
        self.rect.y = self.y
    
    def check_wall_collision(self):
        """Check collision with top and bottom walls."""
        hit_wall = False
        
        if self.y <= 0:
            self.y = 0
            self.velocity_y = -self.velocity_y
            hit_wall = True
        elif self.y >= WINDOW_HEIGHT - self.size:
            self.y = WINDOW_HEIGHT - self.size
            self.velocity_y = -self.velocity_y
            hit_wall = True
        
        return hit_wall
    
    def check_paddle_collision(self, paddle):
        """Check collision with a paddle and handle bounce."""
        if not self.rect.colliderect(paddle.rect):
            return False
        
        # Determine which side of paddle was hit
        ball_center_x = self.x + self.size // 2
        ball_center_y = self.y + self.size // 2
        paddle_center_x = paddle.x + paddle.width // 2
        paddle_center_y = paddle.y + paddle.height // 2
        
        # Calculate relative position on paddle (-1 to 1)
        relative_intersect_y = (ball_center_y - paddle_center_y) / (paddle.height // 2)
        relative_intersect_y = max(-1, min(1, relative_intersect_y))
        
        # Calculate bounce angle (max 60 degrees)
        bounce_angle = relative_intersect_y * math.radians(60)
        
        # Determine direction based on which paddle
        if paddle.is_player:
            # Player paddle (left side)
            if self.velocity_x < 0:  # Only bounce if ball is moving towards paddle
                self.velocity_x = abs(self.velocity_x)
                self.velocity_y = self.speed * math.sin(bounce_angle)
                # Move ball out of paddle
                self.x = paddle.x + paddle.width + 1
                return True
        else:
            # AI paddle (right side)
            if self.velocity_x > 0:  # Only bounce if ball is moving towards paddle
                self.velocity_x = -abs(self.velocity_x)
                self.velocity_y = self.speed * math.sin(bounce_angle)
                # Move ball out of paddle
                self.x = paddle.x - self.size - 1
                return True
        
        return False
    
    def predict_y_at_x(self, target_x):
        """Predict where the ball will be when it reaches target_x."""
        if abs(self.velocity_x) < 0.1:  # Ball not moving horizontally
            return self.y + self.size // 2
        
        time_to_target = (target_x - (self.x + self.size // 2)) / self.velocity_x
        if time_to_target < 0:  # Ball moving away
            return self.y + self.size // 2
        
        predicted_y = self.y + self.size // 2 + self.velocity_y * time_to_target
        
        # Account for wall bounces
        while predicted_y < 0 or predicted_y > WINDOW_HEIGHT:
            if predicted_y < 0:
                predicted_y = -predicted_y
            elif predicted_y > WINDOW_HEIGHT:
                predicted_y = 2 * WINDOW_HEIGHT - predicted_y
        
        return predicted_y
    
    def render(self, screen):
        """Render the ball."""
        # Draw ball with slight glow effect
        pygame.draw.circle(screen, WHITE, 
                         (int(self.x + self.size // 2), int(self.y + self.size // 2)), 
                         self.size // 2)
        
        # Add inner highlight
        pygame.draw.circle(screen, (255, 255, 255, 128), 
                         (int(self.x + self.size // 2 - 2), int(self.y + self.size // 2 - 2)), 
                         max(1, self.size // 4))
    
    def get_center(self):
        """Get the center coordinates of the ball."""
        return (self.x + self.size // 2, self.y + self.size // 2)