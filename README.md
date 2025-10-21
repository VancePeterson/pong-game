# Pong Game

A complete Pong implementation in Python featuring an **intelligent AI opponent** with smooth, human-like movement, 60 FPS gameplay, procedural sound effects, and authentic 8-bit chiptune music.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Pygame](https://img.shields.io/badge/pygame-2.0+-green.svg)

## ✨ Key Features

### 🤖 Intelligent AI Opponent

The AI uses **advanced predictive trajectory calculation** with realistic human-like behavior patterns:

#### Predictive Ball Tracking
- Calculates ball intersection point at paddle position
- Accounts for wall bounces in trajectory prediction
- Uses gradual error drift instead of random jumps for natural uncertainty

#### Three Difficulty Levels

| Difficulty | Speed | Accuracy | Reaction Time | Behavior |
|-----------|-------|----------|---------------|----------|
| **Easy** | 60% | 30% | 200ms | Slower reactions, larger prediction errors, more forgiving |
| **Medium** | 80% | 60% | 100ms | Balanced challenge with moderate speed and accuracy |
| **Hard** | 100% | 90% | 50ms | Fast reactions, high precision, minimal errors |

#### Human-Like Movement
- **Smooth interpolation**: No jittery movement - the AI paddle moves fluidly like a human player
- **Gradual prediction errors**: Errors drift slowly rather than jumping randomly
- **Timed imperfections**: Mistakes occur at realistic intervals, not every frame
- **Strategic positioning**: Returns to center when ball moves away, mimicking defensive play
- **Variable response**: Reaction delays and occasional position errors create believable gameplay

### 🎮 Smooth Gameplay
- **60 FPS**: Consistent frame rate with delta-time physics
- **Progressive difficulty**: Ball speed increases after each paddle hit
- **Visual feedback**: Color-coded screen flashes on scoring (green for player, red for AI)
- **Pause system**: Pause/resume at any time with SPACE

### 🎵 Authentic 8-Bit Audio
- **Procedural sound effects**: Dynamically generated sounds for paddle hits, wall bounces, and scoring
- **Chiptune music**: Original 8-bit music using square waves, triangle waves, and noise
  - Upbeat menu theme with melody and bass line
  - Energetic game background music
  - Victory fanfare
- **Volume controls**: Adjustable music volume and on/off toggle in settings

### 🎯 Polished Interface
- Clean main menu and settings screens
- Adjustable AI difficulty with live preview
- Keyboard-driven navigation
- Game over and pause overlays

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip or uv package manager

### Using UV (Recommended)

```bash
# Run the game directly (UV handles everything)
uv run main.py

# Run with enhanced audio (includes numpy)
uv run --with numpy main.py
```

### Using pip

```bash
# Install dependencies
pip install -r requirements.txt

# Run the game
python main.py
```

### Manual Installation

```bash
# Install required packages
pip install pygame numpy

# Run the game
python main.py
```

## 🎮 Controls

### Gameplay
| Action | Keys |
|--------|------|
| Move paddle up | `W` or `↑` |
| Move paddle down | `S` or `↓` |
| Pause/Resume | `SPACE` |
| Return to menu | `ESC` |

### Menu Navigation
| Action | Keys |
|--------|------|
| Navigate options | `↑` / `↓` |
| Select item | `SPACE` or `ENTER` |
| Adjust settings | `←` / `→` |

## 🎯 Game Rules

- First player to **5 points** wins
- Ball bounces off paddles and top/bottom walls
- Ball speed increases with each paddle hit (up to maximum)
- Score when ball passes opponent's paddle

## 🏗️ Project Structure

```
pong_game/
├── main.py                  # Entry point and initialization
├── src/
│   ├── game.py             # Main game loop, state management
│   ├── paddle.py           # Paddle physics and movement
│   ├── ball.py             # Ball physics, collision detection
│   ├── ai.py               # AI opponent with difficulty system
│   ├── menu.py             # Menu system and navigation
│   ├── sound_manager.py    # Procedural sound effects
│   ├── music_manager.py    # 8-bit chiptune music
│   └── constants.py        # Game configuration
├── requirements.txt
├── pyproject.toml
└── README.md
```

## 🧠 AI Algorithm Deep Dive

The AI opponent in this game implements sophisticated behavior that feels challenging yet fair:

### Core Algorithm

1. **Ball Tracking**
   - AI monitors ball position and velocity every frame
   - Determines if ball is moving toward or away from AI paddle

2. **Trajectory Prediction**
   ```
   When ball moves toward AI:
   - Calculate time until ball reaches paddle X position
   - Project ball Y position at that time
   - Account for wall bounces in the projection
   - Apply difficulty-based prediction error
   ```

3. **Smooth Target Interpolation**
   ```python
   # Gradual movement toward target (not instant)
   smooth_target += (target - smooth_target) * smoothing_factor
   ```
   - Prevents jittery, robotic movement
   - Creates fluid, human-like paddle motion

4. **Gradual Error Drift**
   ```python
   # Errors change slowly, not randomly each frame
   error += random.uniform(-2, 2)  # Small incremental changes
   error = clamp(error, -max_error, max_error)
   ```
   - Mimics human uncertainty and tracking imperfection
   - More realistic than random jumps

### Difficulty-Based Parameters

**Easy Mode**
- Speed: 60% of normal paddle speed (with variations)
- Prediction accuracy: 30% (large errors up to 30% of screen height)
- Reaction delay: 200ms between decisions
- Positioning errors: 20% chance of ±30 pixel offset every 0.5s

**Medium Mode**
- Speed: 80% of normal paddle speed
- Prediction accuracy: 60% (moderate errors)
- Reaction delay: 100ms between decisions
- Positioning errors: 10% chance of ±20 pixel offset every 0.5s

**Hard Mode**
- Speed: 100% of normal paddle speed
- Prediction accuracy: 90% (minimal errors)
- Reaction delay: 50ms between decisions
- Positioning errors: 5% chance of ±10 pixel offset every 0.5s

### Realistic Behaviors

- **Reaction Delays**: AI doesn't respond instantly to direction changes
- **Return to Center**: When ball moves away, AI repositions to center (defensive strategy)
- **Timed Imperfections**: Mistakes occur at realistic intervals, not constantly
- **Smooth Movement**: Uses interpolation to eliminate jitter
- **Speed Stability**: Movement speed stays mostly consistent with occasional variations

This creates an AI that feels like playing against a real person - challenging but beatable, with natural imperfections.

## 🔧 Customization

All game parameters can be adjusted in `src/constants.py`:

```python
# Window settings
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
FPS = 60

# Paddle settings
PADDLE_SPEED = 300
PADDLE_HEIGHT = 80

# Ball settings
BALL_SPEED = 250
BALL_SPEED_INCREASE = 20
MAX_BALL_SPEED = 600

# Game rules
WINNING_SCORE = 5

# AI difficulty settings
AI_DIFFICULTY = {
    'easy': {...},
    'medium': {...},
    'hard': {...}
}
```

## 🛠️ Technical Highlights

### Architecture
- **State machine**: Clean separation of game states (MENU, PLAYING, PAUSED, GAME_OVER, SETTINGS)
- **Component-based design**: Modular classes for game objects
- **Event-driven input**: Proper pygame event handling

### Physics
- **Delta-time movement**: Frame-rate independent physics
- **Velocity-based collision**: Accurate ball deflection based on paddle hit position
- **Smooth interpolation**: Target-based paddle movement

### Audio
- **Procedural synthesis**: Waveform generation (square, triangle, noise)
- **Multiple channels**: Simultaneous sound playback
- **Graceful fallback**: Works without numpy (simpler sounds)

## 📦 Dependencies

- **pygame** (required): Core game framework for graphics, input, and audio
- **numpy** (optional): Enhanced sound synthesis with richer audio

## 🐛 Troubleshooting

### Common Issues

**ImportError: No module named 'pygame'**
```bash
pip install pygame
```

**Sound not working**
```bash
# Install numpy for enhanced audio
pip install numpy
```

**Game running too fast/slow**
- Adjust `FPS` in `src/constants.py`

**Controls not responding**
- Ensure game window has focus
- Try both arrow keys and WASD

## 📝 Development

This project demonstrates:
- State machine architecture
- Component-based game design
- AI algorithms and game theory
- Real-time physics simulation
- Procedural audio generation
- Event-driven input handling

### Adding Features
1. Follow existing code structure in `src/`
2. Add constants to `constants.py`
3. Update main game loop in `game.py` if needed
4. Test with all AI difficulty levels

## 📄 License

MIT License - Feel free to use and modify!

## 🙏 Credits

Built with Python and Pygame, featuring original AI implementation with smooth, human-like behavior and procedural audio generation.

---

**Enjoy the game! Challenge yourself against the AI and see if you can beat it on Hard mode!**
