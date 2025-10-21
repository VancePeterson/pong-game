#!/usr/bin/env python3
"""
Pong Game - Main Entry Point
A complete Pong implementation with AI opponent, sound effects, and multiple game modes.
"""

import pygame
import sys
from src.game import Game

def main():
    pygame.init()
    
    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"Error running game: {e}")
        sys.exit(1)
    finally:
        pygame.quit()
        sys.exit(0)

if __name__ == "__main__":
    main()