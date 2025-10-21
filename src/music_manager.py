"""
8-Bit Music Manager
Creates authentic chiptune music using classic waveforms and patterns.
"""

import pygame
import math
import threading
import time

try:
    import numpy as np
    NUMPY_AVAILABLE = True
except ImportError:
    NUMPY_AVAILABLE = False

class ChiptuneGenerator:
    def __init__(self, sample_rate=22050):
        self.sample_rate = sample_rate
        self.channels = 2
        
    def generate_square_wave(self, frequency, duration, duty_cycle=0.5):
        """Generate a square wave (classic 8-bit sound)."""
        frames = int(duration * self.sample_rate)
        arr = []
        
        for i in range(frames):
            time_val = i / self.sample_rate
            wave_pos = (time_val * frequency) % 1.0
            amplitude = 0.3 if wave_pos < duty_cycle else -0.3
            arr.append([amplitude, amplitude])
        
        return arr
    
    def generate_triangle_wave(self, frequency, duration):
        """Generate a triangle wave for softer 8-bit sounds."""
        frames = int(duration * self.sample_rate)
        arr = []
        
        for i in range(frames):
            time_val = i / self.sample_rate
            wave_pos = (time_val * frequency) % 1.0
            if wave_pos < 0.5:
                amplitude = (wave_pos * 4 - 1) * 0.2
            else:
                amplitude = (3 - wave_pos * 4) * 0.2
            arr.append([amplitude, amplitude])
        
        return arr
    
    def generate_noise(self, duration, frequency=1000):
        """Generate noise for percussion sounds."""
        frames = int(duration * self.sample_rate)
        arr = []
        
        noise_val = 0
        for i in range(frames):
            # Simple linear feedback shift register for retro noise
            if i % int(self.sample_rate / frequency) == 0:
                noise_val = ((noise_val << 1) ^ (0x1 if (noise_val & 0x8000) else 0)) & 0xFFFF
            amplitude = ((noise_val & 0xFF) / 128.0 - 1.0) * 0.1
            arr.append([amplitude, amplitude])
        
        return arr

class MusicManager:
    def __init__(self):
        pygame.mixer.pre_init(frequency=22050, size=-16, channels=2, buffer=1024)
        pygame.mixer.init()
        
        self.generator = ChiptuneGenerator()
        self.music_enabled = True
        self.music_volume = 0.3
        self.current_music = None
        self.music_thread = None
        self.should_loop = False
        self.is_playing = False
        
        # Create music tracks
        self.tracks = {}
        self.create_music_tracks()
    
    def create_music_tracks(self):
        """Create original 8-bit music tracks."""
        try:
            # Main menu theme - upbeat and welcoming
            self.tracks['menu'] = self.create_menu_theme()
            
            # Game background music - energetic but not distracting
            self.tracks['game'] = self.create_game_theme()
            
            # Victory fanfare
            self.tracks['victory'] = self.create_victory_theme()
            
        except Exception as e:
            print(f"Warning: Could not create music tracks: {e}")
            self.music_enabled = False
    
    def create_menu_theme(self):
        """Create an upbeat menu theme in classic 8-bit style."""
        # Notes in C major scale (frequencies in Hz)
        notes = {
            'C4': 261.63, 'D4': 293.66, 'E4': 329.63, 'F4': 349.23,
            'G4': 392.00, 'A4': 440.00, 'B4': 493.88, 'C5': 523.25,
            'D5': 587.33, 'E5': 659.25, 'F5': 698.46, 'G5': 783.99
        }
        
        # Simple catchy melody - channel 1 (lead)
        melody = [
            ('C4', 0.3), ('E4', 0.3), ('G4', 0.3), ('C5', 0.3),
            ('G4', 0.2), ('E4', 0.2), ('C4', 0.4),
            ('F4', 0.3), ('A4', 0.3), ('C5', 0.3), ('F5', 0.3),
            ('C5', 0.2), ('A4', 0.2), ('F4', 0.4),
            ('G4', 0.3), ('B4', 0.3), ('D5', 0.3), ('G5', 0.3),
            ('D5', 0.2), ('B4', 0.2), ('G4', 0.4),
            ('C4', 0.6), ('E4', 0.6), ('G4', 1.2)
        ]
        
        # Bass line - channel 2 (bass)
        bass = [
            ('C4', 1.2), ('F4', 1.2), ('G4', 1.2), ('C4', 2.4)
        ]
        
        # Create the track
        lead_samples = []
        bass_samples = []
        
        for note, duration in melody:
            freq = notes[note]
            samples = self.generator.generate_square_wave(freq, duration, 0.25)
            lead_samples.extend(samples)
        
        for note, duration in bass:
            freq = notes[note] / 2  # One octave lower
            samples = self.generator.generate_square_wave(freq, duration, 0.5)
            bass_samples.extend(samples)
        
        # Mix the channels
        max_len = max(len(lead_samples), len(bass_samples))
        mixed_samples = []
        
        for i in range(max_len):
            lead_val = lead_samples[i] if i < len(lead_samples) else [0, 0]
            bass_val = bass_samples[i] if i < len(bass_samples) else [0, 0]
            
            mixed = [
                lead_val[0] * 0.6 + bass_val[0] * 0.4,
                lead_val[1] * 0.6 + bass_val[1] * 0.4
            ]
            mixed_samples.append(mixed)
        
        # Convert to pygame sound
        if NUMPY_AVAILABLE:
            arr = np.array(mixed_samples, dtype=np.float32)
            arr = (arr * 32767).astype(np.int16)
            return pygame.sndarray.make_sound(arr)
        else:
            # Fallback without numpy
            arr = [[int(sample[0] * 32767), int(sample[1] * 32767)] for sample in mixed_samples]
            return pygame.sndarray.make_sound(arr)
    
    def create_game_theme(self):
        """Create energetic but non-distracting game music."""
        notes = {
            'C4': 261.63, 'D4': 293.66, 'E4': 329.63, 'F4': 349.23,
            'G4': 392.00, 'A4': 440.00, 'B4': 493.88, 'C5': 523.25
        }
        
        # More minimal, rhythmic pattern for gameplay
        melody = [
            ('C4', 0.4), ('G4', 0.4), ('E4', 0.4), ('G4', 0.4),
            ('F4', 0.4), ('C5', 0.4), ('A4', 0.4), ('F4', 0.4),
            ('G4', 0.4), ('D4', 0.4), ('B4', 0.4), ('G4', 0.4),
            ('C4', 1.6)
        ]
        
        samples = []
        for note, duration in melody:
            freq = notes[note]
            note_samples = self.generator.generate_triangle_wave(freq, duration)
            samples.extend(note_samples)
        
        if NUMPY_AVAILABLE:
            arr = np.array(samples, dtype=np.float32)
            arr = (arr * 32767).astype(np.int16)
            return pygame.sndarray.make_sound(arr)
        else:
            arr = [[int(sample[0] * 32767), int(sample[1] * 32767)] for sample in samples]
            return pygame.sndarray.make_sound(arr)
    
    def create_victory_theme(self):
        """Create a short victory fanfare."""
        notes = {
            'C4': 261.63, 'E4': 329.63, 'G4': 392.00, 'C5': 523.25, 'E5': 659.25
        }
        
        victory_melody = [
            ('C4', 0.2), ('E4', 0.2), ('G4', 0.2), ('C5', 0.4),
            ('G4', 0.2), ('C5', 0.2), ('E5', 0.6)
        ]
        
        samples = []
        for note, duration in victory_melody:
            freq = notes[note]
            note_samples = self.generator.generate_square_wave(freq, duration, 0.3)
            samples.extend(note_samples)
        
        if NUMPY_AVAILABLE:
            arr = np.array(samples, dtype=np.float32)
            arr = (arr * 32767).astype(np.int16)
            return pygame.sndarray.make_sound(arr)
        else:
            arr = [[int(sample[0] * 32767), int(sample[1] * 32767)] for sample in samples]
            return pygame.sndarray.make_sound(arr)
    
    def play_music(self, track_name, loop=True):
        """Play a music track."""
        if not self.music_enabled or track_name not in self.tracks:
            return
        
        self.stop_music()
        self.current_music = self.tracks[track_name]
        self.should_loop = loop
        self.is_playing = True
        
        # Start music in a separate thread
        self.music_thread = threading.Thread(target=self._music_loop, daemon=True)
        self.music_thread.start()
    
    def _music_loop(self):
        """Internal music loop for continuous playback."""
        channel = pygame.mixer.Channel(0)  # Dedicated channel for music
        
        while self.is_playing and self.current_music:
            channel.play(self.current_music)
            channel.set_volume(self.music_volume)
            
            # Wait for the sound to finish
            while channel.get_busy() and self.is_playing:
                time.sleep(0.1)
            
            if not self.should_loop:
                break
    
    def stop_music(self):
        """Stop currently playing music."""
        self.is_playing = False
        pygame.mixer.Channel(0).stop()
        
        if self.music_thread and self.music_thread.is_alive():
            self.music_thread.join(timeout=1.0)
    
    def set_music_volume(self, volume):
        """Set music volume (0.0 to 1.0)."""
        self.music_volume = max(0.0, min(1.0, volume))
        if self.is_playing:
            pygame.mixer.Channel(0).set_volume(self.music_volume)
    
    def toggle_music(self):
        """Toggle music on/off."""
        self.music_enabled = not self.music_enabled
        if not self.music_enabled:
            self.stop_music()
        return self.music_enabled
    
    def cleanup(self):
        """Clean up music resources."""
        self.stop_music()