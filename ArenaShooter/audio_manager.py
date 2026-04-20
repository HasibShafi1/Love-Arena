import wave
import struct
import math
import os
import pygame

class AudioManager:
    """
    Synthesizes and manages audio files to ensure 100% portability without external assets.
    Securely loads external meme assets with auto-generated fallbacks protecting against crashes.
    """
    def __init__(self, base_dir):
        self.sounds = {}
        self.base_dir = base_dir
        self.assets_dir = os.path.join(base_dir, "assets", "audio")
        
        if not pygame.mixer.get_init():
            pygame.mixer.init()
            
        self._generate_all_sounds()
        self._load_all_sounds()

    def _generate_sine_wave(self, filepath, freq_start, freq_end, duration_sec, volume=0.5, decay=True):
        if os.path.exists(filepath): return
        sample_rate = 44100
        num_samples = int(sample_rate * duration_sec)
        
        # Make directories if completely missing
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
            
        with wave.open(filepath, 'w') as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(sample_rate)
            
            for i in range(num_samples):
                t = float(i) / sample_rate
                progress = i / num_samples
                current_freq = freq_start + (freq_end - freq_start) * progress
                value = math.sin(2.0 * math.pi * current_freq * t)
                if decay: value *= (1.0 - progress)
                int_val = int(value * volume * 32767.0)
                int_val = max(-32768, min(32767, int_val))
                wav_file.writeframesraw(struct.pack('<h', int_val))

    def _generate_noise_wave(self, filepath, duration_sec, volume=0.5):
        import random
        if os.path.exists(filepath): return
        sample_rate = 44100
        num_samples = int(sample_rate * duration_sec)
        
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        with wave.open(filepath, 'w') as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(sample_rate)
            for i in range(num_samples):
                progress = i / num_samples
                value = random.uniform(-1.0, 1.0)
                value *= (1.0 - progress)
                int_val = int(value * volume * 32767.0)
                int_val = max(-32768, min(32767, int_val))
                wav_file.writeframesraw(struct.pack('<h', int_val))

    def _generate_all_sounds(self):
        # Audio generation pointing explicitly into the assets fallback location
        self._generate_sine_wave(os.path.join(self.assets_dir, "shoot.wav"), 1000, 400, 0.1, 0.2)
        self._generate_sine_wave(os.path.join(self.assets_dir, "hit.wav"), 80, 40, 0.2, 0.6) # Thud
        self._generate_noise_wave(os.path.join(self.assets_dir, "explosion.wav"), 0.4, 0.5) # Shatter noise
        self._generate_sine_wave(os.path.join(self.assets_dir, "click.wav"), 400, 400, 0.05, 0.3, False)
        # FAAAHAH meme placeholder - dramatic downward sweeping bass drop simulating extreme despair
        self._generate_sine_wave(os.path.join(self.assets_dir, "faaah.wav"), 150, 20, 1.5, 0.8)

    def _load_all_sounds(self):
        try:
            self.sounds["shoot"]     = pygame.mixer.Sound(os.path.join(self.assets_dir, "shoot.wav"))
            self.sounds["hit"]       = pygame.mixer.Sound(os.path.join(self.assets_dir, "hit.wav"))
            self.sounds["explosion"] = pygame.mixer.Sound(os.path.join(self.assets_dir, "explosion.wav"))
            self.sounds["click"]     = pygame.mixer.Sound(os.path.join(self.assets_dir, "click.wav"))
            self.sounds["gameover"]  = pygame.mixer.Sound(os.path.join(self.assets_dir, "faaah.wav"))

            # Load your custom sounds
            nope_path = os.path.join(self.assets_dir, "nope.wav")
            if os.path.exists(nope_path):
                self.sounds["nope"] = pygame.mixer.Sound(nope_path)
                self.sounds["hit"]  = self.sounds["nope"] # Map hit to nope as requested
            else:
                # Fallback: reuse the hit synthesized sound
                self.sounds["nope"] = self.sounds["hit"]

        except Exception as e:
            print("Warning: Audio subsystem initialization failed.", e)

    def play_music(self, filename, volume=0.4):
        """Start a looping background track using pygame.mixer.music."""
        path = os.path.join(self.assets_dir, filename)
        if not os.path.exists(path):
            return
        try:
            pygame.mixer.music.load(path)
            pygame.mixer.music.set_volume(volume)
            pygame.mixer.music.play(-1)  # -1 = loop forever
        except Exception as e:
            print("Warning: Could not play music:", e)

    def stop_music(self):
        """Stop the background music."""
        try:
            pygame.mixer.music.stop()
        except:
            pass

    def play(self, sound_name):
        if sound_name in self.sounds:
            self.sounds[sound_name].play()
