"""
Sound Manager
Handles all sound effects and audio in the game.
Uses procedurally generated sounds to avoid external dependencies.
"""

import pygame
import math

try:
    import numpy as np
    NUMPY_AVAILABLE = True
except ImportError:
    NUMPY_AVAILABLE = False

class SoundManager:
    def __init__(self):
        # Initialize pygame mixer
        pygame.mixer.pre_init(frequency=22050, size=-16, channels=2, buffer=512)
        pygame.mixer.init()
        
        # Create sound effects
        self.sounds = {}
        self.create_sounds()
        
        # Sound settings
        self.enabled = True
        self.volume = 0.7
    
    def create_sounds(self):
        """Create procedurally generated sound effects."""
        try:
            if NUMPY_AVAILABLE:
                # Paddle hit sound - sharp click
                self.sounds['paddle_hit'] = self.create_paddle_sound()
                
                # Wall hit sound - softer thud
                self.sounds['wall_hit'] = self.create_wall_sound()
                
                # Score sound - victory chime
                self.sounds['score'] = self.create_score_sound()
            else:
                # Create simple beep sounds without numpy
                self.sounds['paddle_hit'] = self.create_simple_sound(800, 0.1, 0.3)
                self.sounds['wall_hit'] = self.create_simple_sound(400, 0.15, 0.2)
                self.sounds['score'] = self.create_simple_sound(600, 0.3, 0.25)
            
        except Exception as e:
            print(f"Warning: Could not create sounds: {e}")
            self.enabled = False
    
    def create_paddle_sound(self):
        """Create a sharp paddle hit sound."""
        duration = 0.1  # seconds
        sample_rate = 22050
        frames = int(duration * sample_rate)
        
        # Create a sharp click with quick decay
        arr = np.zeros((frames, 2))
        
        for i in range(frames):
            time = i / sample_rate
            # Sharp attack with exponential decay
            amplitude = np.exp(-time * 30) * 0.3
            
            # Mix of frequencies for realistic paddle sound
            frequency1 = 800 + np.sin(time * 50) * 100
            frequency2 = 1200
            
            wave1 = np.sin(2 * np.pi * frequency1 * time)
            wave2 = np.sin(2 * np.pi * frequency2 * time) * 0.5
            
            sample = (wave1 + wave2) * amplitude
            arr[i] = [sample, sample]
        
        # Convert to pygame sound
        arr = (arr * 32767).astype(np.int16)
        return pygame.sndarray.make_sound(arr)
    
    def create_wall_sound(self):
        """Create a softer wall bounce sound."""
        duration = 0.15
        sample_rate = 22050
        frames = int(duration * sample_rate)
        
        arr = np.zeros((frames, 2))
        
        for i in range(frames):
            time = i / sample_rate
            # Softer attack with gradual decay
            amplitude = np.exp(-time * 15) * 0.2
            
            # Lower frequencies for wall bounce
            frequency = 400 + np.sin(time * 20) * 50
            wave = np.sin(2 * np.pi * frequency * time)
            
            sample = wave * amplitude
            arr[i] = [sample, sample]
        
        arr = (arr * 32767).astype(np.int16)
        return pygame.sndarray.make_sound(arr)
    
    def create_score_sound(self):
        """Create a victory/score sound."""
        duration = 0.5
        sample_rate = 22050
        frames = int(duration * sample_rate)
        
        arr = np.zeros((frames, 2))
        
        for i in range(frames):
            time = i / sample_rate
            # Rising pitch with fade out
            amplitude = max(0, 1 - time * 2) * 0.25
            
            # Musical chord progression
            freq1 = 523  # C5
            freq2 = 659  # E5
            freq3 = 784  # G5
            
            # Add slight vibrato
            vibrato = 1 + np.sin(time * 8) * 0.02
            
            wave1 = np.sin(2 * np.pi * freq1 * time * vibrato)
            wave2 = np.sin(2 * np.pi * freq2 * time * vibrato) * 0.7
            wave3 = np.sin(2 * np.pi * freq3 * time * vibrato) * 0.5
            
            sample = (wave1 + wave2 + wave3) * amplitude
            arr[i] = [sample, sample]
        
        arr = (arr * 32767).astype(np.int16)
        return pygame.sndarray.make_sound(arr)
    
    def create_simple_sound(self, frequency, duration, amplitude):
        """Create a simple sine wave sound without numpy."""
        sample_rate = 22050
        frames = int(duration * sample_rate)
        
        arr = []
        for i in range(frames):
            time = i / sample_rate
            # Simple exponential decay
            current_amplitude = amplitude * math.exp(-time * 10)
            
            # Sine wave
            sample_value = math.sin(2 * math.pi * frequency * time) * current_amplitude
            
            # Convert to 16-bit integer
            sample_int = int(sample_value * 32767)
            arr.append([sample_int, sample_int])  # Stereo
        
        # Convert to pygame sound
        return pygame.sndarray.make_sound(arr)
    
    def play_paddle_hit(self):
        """Play paddle hit sound."""
        if self.enabled and 'paddle_hit' in self.sounds:
            self.sounds['paddle_hit'].set_volume(self.volume)
            self.sounds['paddle_hit'].play()
    
    def play_wall_hit(self):
        """Play wall hit sound."""
        if self.enabled and 'wall_hit' in self.sounds:
            self.sounds['wall_hit'].set_volume(self.volume * 0.8)
            self.sounds['wall_hit'].play()
    
    def play_score(self):
        """Play score sound."""
        if self.enabled and 'score' in self.sounds:
            self.sounds['score'].set_volume(self.volume * 0.6)
            self.sounds['score'].play()
    
    def set_volume(self, volume):
        """Set master volume (0.0 to 1.0)."""
        self.volume = max(0.0, min(1.0, volume))
    
    def toggle_sound(self):
        """Toggle sound on/off."""
        self.enabled = not self.enabled
        return self.enabled