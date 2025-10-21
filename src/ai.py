"""
AI Class
Implements the AI opponent with adjustable difficulty levels and realistic behavior.
"""

import random
import time
from src.constants import *

class AI:
    def __init__(self, difficulty='medium'):
        self.difficulty = difficulty
        self.settings = AI_DIFFICULTY[difficulty]

        # AI state
        self.target_y = 0
        self.last_decision_time = 0
        self.reaction_delay = self.settings['reaction_delay']
        self.prediction_error = 0

        # Movement smoothing
        self.current_speed_multiplier = self.settings['speed_multiplier']
        self.smooth_target_y = 0  # Smoothed target position
        self.last_imperfection_time = 0  # Track when we last added imperfections
        
    def set_difficulty(self, difficulty):
        """Change AI difficulty."""
        if difficulty in AI_DIFFICULTY:
            self.difficulty = difficulty
            self.settings = AI_DIFFICULTY[difficulty]
            self.current_speed_multiplier = self.settings['speed_multiplier']
    
    def update(self, ball, paddle, dt):
        """Update AI logic and paddle movement."""
        current_time = time.time()

        # Only make decisions after reaction delay
        if current_time - self.last_decision_time >= self.reaction_delay:
            self.make_decision(ball, paddle)
            self.last_decision_time = current_time

        # Smooth the target position to reduce jitter
        # Interpolate smoothly between current smooth target and new target
        smoothing_factor = 0.15  # Lower = smoother but slower response
        self.smooth_target_y += (self.target_y - self.smooth_target_y) * smoothing_factor

        # Apply speed multiplier to paddle (keep it consistent)
        original_speed = paddle.speed
        paddle.speed = PADDLE_SPEED * self.current_speed_multiplier

        # Move paddle towards smoothed target
        paddle.set_target_y(self.smooth_target_y)

        # Restore original speed
        paddle.speed = original_speed
    
    def make_decision(self, ball, paddle):
        """Make AI movement decision based on ball position and difficulty."""
        ball_center_x, ball_center_y = ball.get_center()
        paddle_center_y = paddle.get_center_y()

        # Determine target based on ball movement
        if ball.velocity_x > 0:  # Ball moving towards AI
            # Predict where ball will be when it reaches paddle
            predicted_y = ball.predict_y_at_x(paddle.x)

            # Add prediction error based on difficulty
            accuracy = self.settings['prediction_accuracy']
            max_error = (1 - accuracy) * WINDOW_HEIGHT * 0.3

            # Gradually drift the prediction error (smooth, player-like imperfection)
            error_change = random.uniform(-2, 2)  # Much smaller changes for smoothness
            self.prediction_error += error_change
            self.prediction_error = max(-max_error, min(max_error, self.prediction_error))

            predicted_y += self.prediction_error

            # Target the center of the paddle to the predicted ball position
            self.target_y = predicted_y - paddle.height // 2

        else:  # Ball moving away from AI
            # Return to center when ball is moving away (smoothly, like a human player)
            center_y = WINDOW_HEIGHT // 2 - paddle.height // 2
            self.target_y = center_y

        # Add difficulty-based imperfections (less frequently)
        self.add_difficulty_imperfections(ball, paddle)
    
    def add_difficulty_imperfections(self, ball, paddle):
        """Add imperfections based on difficulty level."""
        current_time = time.time()

        # Only add imperfections occasionally (not every decision)
        # This prevents constant jitter and makes movement more human-like
        if current_time - self.last_imperfection_time < 0.5:
            return

        if self.difficulty == 'easy':
            # Easy AI has occasional positioning errors
            if random.random() < 0.2:
                # Small, smooth error in target position
                error = random.uniform(-30, 30)
                self.target_y += error
                self.last_imperfection_time = current_time

            # Keep speed multiplier stable (don't change it constantly)
            if random.random() < 0.1:
                self.current_speed_multiplier = max(0.5,
                    self.settings['speed_multiplier'] + random.uniform(-0.15, 0))

        elif self.difficulty == 'medium':
            # Medium AI has rare positioning errors
            if random.random() < 0.1:
                error = random.uniform(-20, 20)
                self.target_y += error
                self.last_imperfection_time = current_time

            # Very stable speed
            if random.random() < 0.05:
                self.current_speed_multiplier = max(0.7,
                    self.settings['speed_multiplier'] + random.uniform(-0.08, 0.05))

        elif self.difficulty == 'hard':
            # Hard AI has minimal errors
            if random.random() < 0.05:
                error = random.uniform(-10, 10)
                self.target_y += error
                self.last_imperfection_time = current_time

            # Almost constant speed
            if random.random() < 0.02:
                self.current_speed_multiplier = max(0.9,
                    self.settings['speed_multiplier'] + random.uniform(-0.03, 0.03))

        # Ensure target is within screen bounds
        self.target_y = max(0, min(self.target_y, WINDOW_HEIGHT - paddle.height))
    
    def get_difficulty_info(self):
        """Get current difficulty information."""
        return {
            'difficulty': self.difficulty,
            'speed_multiplier': self.current_speed_multiplier,
            'prediction_accuracy': self.settings['prediction_accuracy'],
            'reaction_delay': self.reaction_delay
        }