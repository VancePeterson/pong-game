"""
Menu System
Handles main menu, settings menu, and menu navigation.
"""

import pygame
from src.constants import *

class Menu:
    def __init__(self, menu_font, text_font):
        self.menu_font = menu_font
        self.text_font = text_font
        
        # Menu states
        self.main_menu_items = ['Play', 'Settings', 'Quit']
        self.settings_menu_items = ['AI Difficulty', 'Music Volume', 'Music On/Off', 'Back']
        self.selected_item = 0
        
        # Settings
        self.difficulty_options = ['easy', 'medium', 'hard']
        self.selected_difficulty = 1  # medium by default
        
        # Music settings
        self.music_volume_levels = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
        self.selected_volume = 3  # 0.3 by default
    
    def handle_keypress(self, key, game):
        """Handle keypress in main menu."""
        if key == pygame.K_UP:
            self.selected_item = (self.selected_item - 1) % len(self.main_menu_items)
        elif key == pygame.K_DOWN:
            self.selected_item = (self.selected_item + 1) % len(self.main_menu_items)
        elif key == pygame.K_RETURN or key == pygame.K_SPACE:
            self.execute_menu_action(game)
    
    def handle_settings_keypress(self, key, game):
        """Handle keypress in settings menu."""
        if key == pygame.K_UP:
            self.selected_item = (self.selected_item - 1) % len(self.settings_menu_items)
        elif key == pygame.K_DOWN:
            self.selected_item = (self.selected_item + 1) % len(self.settings_menu_items)
        elif key == pygame.K_LEFT or key == pygame.K_RIGHT:
            if self.selected_item == 0:  # AI Difficulty
                if key == pygame.K_LEFT:
                    self.selected_difficulty = (self.selected_difficulty - 1) % len(self.difficulty_options)
                else:
                    self.selected_difficulty = (self.selected_difficulty + 1) % len(self.difficulty_options)
                
                # Update game AI difficulty
                new_difficulty = self.difficulty_options[self.selected_difficulty]
                game.ai_difficulty = new_difficulty
                if game.ai:
                    game.ai.set_difficulty(new_difficulty)
            
            elif self.selected_item == 1:  # Music Volume
                if key == pygame.K_LEFT:
                    self.selected_volume = max(0, self.selected_volume - 1)
                else:
                    self.selected_volume = min(len(self.music_volume_levels) - 1, self.selected_volume + 1)
                
                # Update game music volume
                new_volume = self.music_volume_levels[self.selected_volume]
                game.music_manager.set_music_volume(new_volume)
        elif key == pygame.K_RETURN or key == pygame.K_SPACE:
            if self.selected_item == 2:  # Music On/Off
                game.music_manager.toggle_music()
                if game.music_manager.music_enabled and game.state == SETTINGS:
                    game.music_manager.play_music('menu', loop=True)
            elif self.selected_item == 3:  # Back
                game.state = MENU
                self.selected_item = 0
        elif key == pygame.K_ESCAPE:
            game.state = MENU
            self.selected_item = 0
    
    def execute_menu_action(self, game):
        """Execute the selected menu action."""
        action = self.main_menu_items[self.selected_item]
        
        if action == 'Play':
            game.start_game()
        elif action == 'Settings':
            game.state = SETTINGS
            self.selected_item = 0
        elif action == 'Quit':
            game.running = False
    
    def render(self, screen):
        """Render the main menu."""
        # Title
        title_text = self.menu_font.render("PONG", True, WHITE)
        screen.blit(title_text, 
                   (WINDOW_WIDTH // 2 - title_text.get_width() // 2, 150))
        
        # Menu items
        y_offset = 280
        for i, item in enumerate(self.main_menu_items):
            color = GREEN if i == self.selected_item else WHITE
            text = self.text_font.render(item, True, color)
            
            x = WINDOW_WIDTH // 2 - text.get_width() // 2
            y = y_offset + i * 40
            
            screen.blit(text, (x, y))
            
            # Draw selection indicator
            if i == self.selected_item:
                pygame.draw.rect(screen, GREEN, 
                               (x - 10, y - 2, text.get_width() + 20, text.get_height() + 4), 2)
        
        # Instructions
        instructions = [
            "Use UP/DOWN arrows to navigate",
            "Press SPACE or ENTER to select",
            "ESC to pause during game"
        ]
        
        y_start = WINDOW_HEIGHT - 120
        for i, instruction in enumerate(instructions):
            text = pygame.font.Font(None, 18).render(instruction, True, GRAY)
            screen.blit(text, 
                       (WINDOW_WIDTH // 2 - text.get_width() // 2, y_start + i * 20))
    
    def render_settings(self, screen, current_difficulty, music_manager=None):
        """Render the settings menu."""
        # Title
        title_text = self.menu_font.render("SETTINGS", True, WHITE)
        screen.blit(title_text, 
                   (WINDOW_WIDTH // 2 - title_text.get_width() // 2, 150))
        
        # Settings items
        y_offset = 250
        
        # AI Difficulty setting
        color = GREEN if self.selected_item == 0 else WHITE
        difficulty_text = self.text_font.render("AI Difficulty:", True, color)
        screen.blit(difficulty_text, (200, y_offset))
        
        # Difficulty options
        difficulty_display = current_difficulty.upper()
        difficulty_value = self.text_font.render(difficulty_display, True, color)
        screen.blit(difficulty_value, (400, y_offset))
        
        # Arrows for difficulty
        if self.selected_item == 0:
            left_arrow = self.text_font.render("<", True, color)
            right_arrow = self.text_font.render(">", True, color)
            screen.blit(left_arrow, (370, y_offset))
            screen.blit(right_arrow, (400 + difficulty_value.get_width() + 10, y_offset))
        
        # Music Volume setting
        y_offset += 40
        color = GREEN if self.selected_item == 1 else WHITE
        volume_text = self.text_font.render("Music Volume:", True, color)
        screen.blit(volume_text, (200, y_offset))
        
        # Volume value
        if music_manager:
            current_volume = int(music_manager.music_volume * 100)
            volume_display = f"{current_volume}%"
        else:
            volume_display = f"{int(self.music_volume_levels[self.selected_volume] * 100)}%"
        
        volume_value = self.text_font.render(volume_display, True, color)
        screen.blit(volume_value, (400, y_offset))
        
        # Arrows for volume
        if self.selected_item == 1:
            left_arrow = self.text_font.render("<", True, color)
            right_arrow = self.text_font.render(">", True, color)
            screen.blit(left_arrow, (370, y_offset))
            screen.blit(right_arrow, (400 + volume_value.get_width() + 10, y_offset))
        
        # Music On/Off setting
        y_offset += 40
        color = GREEN if self.selected_item == 2 else WHITE
        music_text = self.text_font.render("Music:", True, color)
        screen.blit(music_text, (200, y_offset))
        
        # Music status
        if music_manager:
            music_status = "ON" if music_manager.music_enabled else "OFF"
        else:
            music_status = "ON"
        
        status_color = GREEN if music_status == "ON" else RED
        if self.selected_item == 2:
            status_color = color
        
        music_value = self.text_font.render(music_status, True, status_color)
        screen.blit(music_value, (400, y_offset))
        
        # Selection indicator for music toggle
        if self.selected_item == 2:
            pygame.draw.rect(screen, color, 
                           (400 - 10, y_offset - 2, 
                            music_value.get_width() + 20, 
                            music_value.get_height() + 4), 2)
        
        # Back button
        y_offset += 60
        color = GREEN if self.selected_item == 3 else WHITE
        back_text = self.text_font.render("Back", True, color)
        screen.blit(back_text, 
                   (WINDOW_WIDTH // 2 - back_text.get_width() // 2, y_offset))
        
        if self.selected_item == 3:
            pygame.draw.rect(screen, GREEN, 
                           (WINDOW_WIDTH // 2 - back_text.get_width() // 2 - 10, 
                            y_offset - 2, 
                            back_text.get_width() + 20, 
                            back_text.get_height() + 4), 2)
        
        # Instructions
        instructions = [
            "Use UP/DOWN to navigate",
            "Use LEFT/RIGHT to change values",
            "Press SPACE to toggle music on/off",
            "Press ESC or select Back to return"
        ]
        
        y_start = WINDOW_HEIGHT - 120
        for i, instruction in enumerate(instructions):
            text = pygame.font.Font(None, 18).render(instruction, True, GRAY)
            screen.blit(text, 
                       (WINDOW_WIDTH // 2 - text.get_width() // 2, y_start + i * 20))
        
        # Difficulty descriptions
        descriptions = {
            'easy': "Slow and predictable",
            'medium': "Balanced challenge", 
            'hard': "Fast and accurate"
        }
        
        desc_text = descriptions.get(current_difficulty, "")
        if desc_text:
            desc_render = pygame.font.Font(None, 20).render(desc_text, True, GRAY)
            screen.blit(desc_render, 
                       (WINDOW_WIDTH // 2 - desc_render.get_width() // 2, 320))