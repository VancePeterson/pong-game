"""
Game Constants
All game configuration values and constants.
"""

# Window dimensions
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
FPS = 60

# Colors (RGB)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Paddle settings
PADDLE_WIDTH = 15
PADDLE_HEIGHT = 80
PADDLE_SPEED = 300  # pixels per second
PADDLE_MARGIN = 50

# Ball settings
BALL_SIZE = 15
BALL_SPEED = 250  # initial speed in pixels per second
BALL_SPEED_INCREASE = 20  # speed increase after paddle hit
MAX_BALL_SPEED = 600

# Game settings
WINNING_SCORE = 5
SCORE_FONT_SIZE = 48
MENU_FONT_SIZE = 36
TEXT_FONT_SIZE = 24

# AI difficulty settings
AI_DIFFICULTY = {
    'easy': {
        'speed_multiplier': 0.6,
        'prediction_accuracy': 0.3,
        'reaction_delay': 0.2
    },
    'medium': {
        'speed_multiplier': 0.8,
        'prediction_accuracy': 0.6,
        'reaction_delay': 0.1
    },
    'hard': {
        'speed_multiplier': 1.0,
        'prediction_accuracy': 0.9,
        'reaction_delay': 0.05
    }
}

# Game states
MENU = 'menu'
PLAYING = 'playing'
PAUSED = 'paused'
GAME_OVER = 'game_over'
SETTINGS = 'settings'