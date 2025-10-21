"""
Main Game Class
Handles the main game loop, state management, and coordinates all game components.
"""

import pygame
import random
from src.constants import *
from src.paddle import Paddle
from src.ball import Ball
from src.ai import AI
from src.sound_manager import SoundManager
from src.music_manager import MusicManager
from src.menu import Menu

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Pong Game")
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = MENU
        
        # Initialize fonts
        pygame.font.init()
        self.score_font = pygame.font.Font(None, SCORE_FONT_SIZE)
        self.menu_font = pygame.font.Font(None, MENU_FONT_SIZE)
        self.text_font = pygame.font.Font(None, TEXT_FONT_SIZE)
        
        # Game objects
        self.player_paddle = None
        self.ai_paddle = None
        self.ball = None
        self.ai = None
        self.sound_manager = SoundManager()
        self.music_manager = MusicManager()
        self.menu = Menu(self.menu_font, self.text_font)
        
        # Game state
        self.player_score = 0
        self.ai_score = 0
        self.ai_difficulty = 'medium'
        self.paused = False
        
        # Visual effects
        self.screen_flash = 0
        self.last_scorer = None
        
        self.init_game_objects()
        
        # Start menu music
        self.music_manager.play_music('menu', loop=True)
    
    def init_game_objects(self):
        """Initialize game objects for a new game."""
        # Create paddles
        self.player_paddle = Paddle(
            x=PADDLE_MARGIN,
            y=WINDOW_HEIGHT // 2 - PADDLE_HEIGHT // 2,
            is_player=True
        )
        
        self.ai_paddle = Paddle(
            x=WINDOW_WIDTH - PADDLE_MARGIN - PADDLE_WIDTH,
            y=WINDOW_HEIGHT // 2 - PADDLE_HEIGHT // 2,
            is_player=False
        )
        
        # Create ball
        self.ball = Ball()
        
        # Create AI
        self.ai = AI(self.ai_difficulty)
    
    def handle_events(self):
        """Handle all pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                if self.state == MENU:
                    self.menu.handle_keypress(event.key, self)
                
                elif self.state == PLAYING:
                    if event.key == pygame.K_SPACE:
                        self.toggle_pause()
                    elif event.key == pygame.K_ESCAPE:
                        self.state = MENU
                        self.music_manager.play_music('menu', loop=True)
                
                elif self.state == PAUSED:
                    if event.key == pygame.K_SPACE:
                        self.toggle_pause()
                    elif event.key == pygame.K_ESCAPE:
                        self.state = MENU
                        self.music_manager.play_music('menu', loop=True)
                
                elif self.state == GAME_OVER:
                    if event.key == pygame.K_SPACE:
                        self.restart_game()
                    elif event.key == pygame.K_ESCAPE:
                        self.state = MENU
                        self.music_manager.play_music('menu', loop=True)
                
                elif self.state == SETTINGS:
                    self.menu.handle_settings_keypress(event.key, self)
    
    def update(self, dt):
        """Update game logic."""
        if self.state == PLAYING and not self.paused:
            # Update paddles
            keys = pygame.key.get_pressed()
            self.player_paddle.update(dt, keys)
            
            # Update AI
            self.ai.update(self.ball, self.ai_paddle, dt)
            self.ai_paddle.update(dt)
            
            # Update ball
            old_ball_x = self.ball.x
            self.ball.update(dt)
            
            # Ball collision with paddles
            if self.ball.check_paddle_collision(self.player_paddle):
                self.sound_manager.play_paddle_hit()
                self.ball.speed += BALL_SPEED_INCREASE
                self.ball.speed = min(self.ball.speed, MAX_BALL_SPEED)
            
            if self.ball.check_paddle_collision(self.ai_paddle):
                self.sound_manager.play_paddle_hit()
                self.ball.speed += BALL_SPEED_INCREASE
                self.ball.speed = min(self.ball.speed, MAX_BALL_SPEED)
            
            # Ball collision with walls (top/bottom)
            if self.ball.check_wall_collision():
                self.sound_manager.play_wall_hit()
            
            # Check for scoring
            if self.ball.x < 0:
                self.ai_score += 1
                self.last_scorer = 'ai'
                self.screen_flash = 10
                self.sound_manager.play_score()
                self.reset_ball()
                
                if self.ai_score >= WINNING_SCORE:
                    self.state = GAME_OVER
                    self.music_manager.play_music('victory', loop=False)
            
            elif self.ball.x > WINDOW_WIDTH:
                self.player_score += 1
                self.last_scorer = 'player'
                self.screen_flash = 10
                self.sound_manager.play_score()
                self.reset_ball()
                
                if self.player_score >= WINNING_SCORE:
                    self.state = GAME_OVER
                    self.music_manager.play_music('victory', loop=False)
        
        # Update screen flash effect
        if self.screen_flash > 0:
            self.screen_flash -= 1
    
    def reset_ball(self):
        """Reset ball to center with random direction."""
        self.ball.reset()
    
    def toggle_pause(self):
        """Toggle pause state."""
        if self.state == PLAYING:
            self.state = PAUSED
        elif self.state == PAUSED:
            self.state = PLAYING
    
    def restart_game(self):
        """Start a new game."""
        self.player_score = 0
        self.ai_score = 0
        self.screen_flash = 0
        self.last_scorer = None
        self.init_game_objects()
        self.state = PLAYING
    
    def start_game(self):
        """Start playing from menu."""
        self.restart_game()
        self.music_manager.play_music('game', loop=True)
    
    def render(self):
        """Render everything to screen."""
        # Screen flash effect
        if self.screen_flash > 0:
            flash_color = GREEN if self.last_scorer == 'player' else RED
            flash_alpha = (self.screen_flash / 10.0) * 50
            flash_surface = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
            flash_surface.set_alpha(flash_alpha)
            flash_surface.fill(flash_color)
            self.screen.fill(BLACK)
            self.screen.blit(flash_surface, (0, 0))
        else:
            self.screen.fill(BLACK)
        
        if self.state == MENU:
            self.menu.render(self.screen)
        
        elif self.state == SETTINGS:
            self.menu.render_settings(self.screen, self.ai_difficulty, self.music_manager)
        
        elif self.state in [PLAYING, PAUSED, GAME_OVER]:
            # Draw center line
            for y in range(0, WINDOW_HEIGHT, 20):
                pygame.draw.rect(self.screen, WHITE, 
                               (WINDOW_WIDTH // 2 - 2, y, 4, 10))
            
            # Draw game objects
            self.player_paddle.render(self.screen)
            self.ai_paddle.render(self.screen)
            self.ball.render(self.screen)
            
            # Draw scores
            player_text = self.score_font.render(str(self.player_score), True, WHITE)
            ai_text = self.score_font.render(str(self.ai_score), True, WHITE)
            
            self.screen.blit(player_text, 
                           (WINDOW_WIDTH // 4 - player_text.get_width() // 2, 50))
            self.screen.blit(ai_text, 
                           (3 * WINDOW_WIDTH // 4 - ai_text.get_width() // 2, 50))
            
            # Draw pause overlay
            if self.state == PAUSED:
                pause_text = self.menu_font.render("PAUSED", True, WHITE)
                resume_text = self.text_font.render("Press SPACE to resume", True, WHITE)
                
                self.screen.blit(pause_text,
                               (WINDOW_WIDTH // 2 - pause_text.get_width() // 2,
                                WINDOW_HEIGHT // 2 - 50))
                self.screen.blit(resume_text,
                               (WINDOW_WIDTH // 2 - resume_text.get_width() // 2,
                                WINDOW_HEIGHT // 2 + 10))
            
            # Draw game over overlay
            elif self.state == GAME_OVER:
                winner = "You Win!" if self.player_score >= WINNING_SCORE else "AI Wins!"
                winner_color = GREEN if self.player_score >= WINNING_SCORE else RED
                
                winner_text = self.menu_font.render(winner, True, winner_color)
                restart_text = self.text_font.render("Press SPACE to play again", True, WHITE)
                menu_text = self.text_font.render("Press ESC for main menu", True, WHITE)
                
                self.screen.blit(winner_text,
                               (WINDOW_WIDTH // 2 - winner_text.get_width() // 2,
                                WINDOW_HEIGHT // 2 - 60))
                self.screen.blit(restart_text,
                               (WINDOW_WIDTH // 2 - restart_text.get_width() // 2,
                                WINDOW_HEIGHT // 2 + 10))
                self.screen.blit(menu_text,
                               (WINDOW_WIDTH // 2 - menu_text.get_width() // 2,
                                WINDOW_HEIGHT // 2 + 40))
        
        pygame.display.flip()
    
    def run(self):
        """Main game loop."""
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0  # Delta time in seconds
            
            self.handle_events()
            self.update(dt)
            self.render()
        
        # Cleanup
        self.music_manager.cleanup()
        pygame.quit()