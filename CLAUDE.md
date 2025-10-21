# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a complete Pong game implementation in Python using Pygame, featuring an intelligent AI opponent, smooth 60 FPS gameplay, sound effects, and polished menus. The game demonstrates advanced game development concepts including physics simulation, AI algorithms, and state management.

## Development Commands

### Running the Game with UV (Recommended)
```bash
uv run main.py
```

### Running with Enhanced Audio
```bash
uv run --with numpy main.py
```

### Alternative with pip
```bash
pip install -r requirements.txt
python main.py
```

### Installing Dependencies Manually
```bash
pip install pygame numpy
```

## Code Architecture

### Core Structure
- **main.py**: Entry point and initialization
- **src/game.py**: Main game loop, state management, event handling
- **src/paddle.py**: Paddle physics with smooth movement
- **src/ball.py**: Ball physics, collision detection, trajectory prediction
- **src/ai.py**: AI opponent with difficulty-based behavior patterns
- **src/menu.py**: Menu system with navigation and settings
- **src/sound_manager.py**: Procedural sound generation (with numpy fallback)
- **src/constants.py**: All game configuration values

### Key Design Patterns
- **State Machine**: Game states (MENU, PLAYING, PAUSED, GAME_OVER, SETTINGS)
- **Component Architecture**: Separate classes for game objects
- **Delta-Time Physics**: Frame-rate independent movement
- **Event-Driven Input**: Proper pygame event handling

### Physics System
- Ball uses velocity-based movement with collision detection
- Paddles have smooth interpolation to target positions
- Collision detection uses pygame Rect objects
- Ball speed increases after paddle hits with configurable maximum

### AI Implementation
The AI uses predictive trajectory calculation with intentional imperfections:
- Predicts ball intersection point when moving toward AI paddle  
- Applies difficulty-based errors and reaction delays
- Returns to center when ball moves away
- Three difficulty levels with different speed, accuracy, and reaction parameters

## Game Configuration

All settings are centralized in `src/constants.py`:
- Window dimensions (800x600 default)
- Physics parameters (speeds, sizes, collision margins)
- AI difficulty settings (speed multipliers, prediction accuracy, reaction delays)  
- Visual settings (colors, fonts, effects)
- Game rules (winning score, speed increases)

## Sound System

The sound manager creates procedural audio effects:
- **With numpy**: Rich sound synthesis with multiple frequencies and effects
- **Without numpy**: Simple sine wave fallback sounds
- Three sound types: paddle hits, wall bounces, scoring
- Volume control and toggle functionality

## State Management

Game states are handled in the main game loop:
- **MENU**: Main menu navigation and selection
- **SETTINGS**: AI difficulty adjustment with live preview
- **PLAYING**: Active gameplay with physics updates
- **PAUSED**: Overlay pause state with resume capability
- **GAME_OVER**: Victory screen with restart options

## Testing & Debugging

To test specific components:
- Run the game and test all difficulty levels
- Verify sound works with and without numpy
- Test pause/resume and menu navigation
- Check collision detection at various angles
- Verify AI behavior patterns match difficulty settings

## Common Modifications

### Adjusting Game Feel
- Modify paddle/ball speeds in constants.py
- Adjust AI difficulty parameters for challenge balance
- Change visual effects timing and colors
- Modify sound parameters for different audio feel

### Adding Features
- New game states: Add to constants and handle in game.py
- Visual effects: Add to render methods with proper state checking
- AI improvements: Modify prediction logic in ai.py
- Additional sounds: Extend sound_manager.py with new effect creation

## Dependencies
- **pygame**: Core game framework for graphics, input, and audio
- **numpy**: Optional for enhanced sound generation (graceful fallback without it)
- **Standard library**: math, random, time for game calculations

The codebase is designed to be easily readable and maintainable, with clear separation of concerns and comprehensive documentation.