import sys
import os
import pygame
from pygame.locals import *

import renderer
from game import Game
from audio_manager import AudioManager
from text_renderer import TextRenderer
from particles import AmbientWorld

class App:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.state = "MENU" # MENU, PLAYING, FREEZE, GAME_OVER, PAUSED
        
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.audio = AudioManager(base_dir)
        self.text_rnd = TextRenderer()
        
        self.game = Game(width, height, self.audio, self.text_rnd)
        self.menu_ambient = AmbientWorld(width, height, num_symbols=50)
        
        self.hover_start = False
        self.hover_quit = False
        self.freeze_timer = 0.0

        # Start background music immediately on launch — loops forever
        self.audio.play_music("na nan na.wav", volume=0.5)

    def handle_menu_events(self, events):
        mouse_x, mouse_y = pygame.mouse.get_pos()
        
        self.hover_start = (self.width/2 - 120 < mouse_x < self.width/2 + 120) and (self.height/2 < mouse_y < self.height/2 + 40)
        self.hover_quit = (self.width/2 - 120 < mouse_x < self.width/2 + 120) and (self.height/2 + 60 < mouse_y < self.height/2 + 100)
        
        for event in events:
            if event.type == MOUSEBUTTONDOWN and event.button == 1:
                if self.hover_start:
                    self.audio.play("click")
                    self.game.reset()
                    pygame.event.clear()
                    # Restart background music in case it stopped after game over
                    self.audio.play_music("na nan na.wav", volume=0.5)
                    self.state = "PLAYING"
                elif self.hover_quit:
                    self.audio.play("click")
                    self.audio.stop_music()
                    pygame.quit()
                    sys.exit()
                    
    def handle_playing_events(self, events):
        for event in events:
            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    self.state = "PAUSED"
                    self.audio.play("click")
                    
        if self.game.game_over:
            self.state = "FREEZE"
            self.freeze_timer = 0.5
            
    def handle_gameover_events(self, events):
        for event in events:
            if event.type == KEYDOWN:
                if event.key == K_r:
                    self.audio.play("click")
                    self.game.reset()
                    pygame.event.clear()
                    # Restart background music when retrying
                    self.audio.play_music("na nan na.wav", volume=0.5)
                    self.state = "PLAYING"
                elif event.key == K_ESCAPE:
                    self.audio.play("click")
                    # Restart background music when going back to menu
                    self.audio.play_music("na nan na.wav", volume=0.5)
                    self.state = "MENU"
                    
    def handle_paused_events(self, events):
        for event in events:
            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    self.audio.play("click")
                    self.state = "PLAYING"

    def update(self, dt, events):
        if self.state == "MENU":
            self.handle_menu_events(events)
            self.menu_ambient.update(dt)
        elif self.state == "PLAYING":
            self.handle_playing_events(events)
            self.game.update(dt)
        elif self.state == "FREEZE":
            self.freeze_timer -= dt
            if self.freeze_timer <= 0:
                # Stop the background music so the faaah plays cleanly
                self.audio.stop_music()
                self.audio.play("gameover")
                self.state = "GAME_OVER"
        elif self.state == "GAME_OVER":
            self.handle_gameover_events(events)
        elif self.state == "PAUSED":
            self.handle_paused_events(events)

    def draw(self):
        renderer.clear_screen()
        
        if self.state == "MENU":
            self.menu_ambient.draw()
            self.text_rnd.draw_text("LOVE ARENA", self.width/2, 100, size=72, color=(255, 50, 100), center=True)
            self.text_rnd.draw_text("LET LOVE NEVER FIND YOU", self.width/2, 170, size=24, color=(200, 200, 255), center=True)
            
            # Start Button
            c1 = (0, 255, 255) if self.hover_start else (200, 200, 200) # Cyan hover
            self.text_rnd.draw_text("> START GAME <" if self.hover_start else "START GAME", self.width/2, self.height/2 + 20, size=32, color=c1, center=True)
            
            # Quit Button
            c2 = (255, 50, 50) if self.hover_quit else (200, 200, 200)
            self.text_rnd.draw_text("> QUIT <" if self.hover_quit else "QUIT", self.width/2, self.height/2 + 80, size=32, color=c2, center=True)
            
            # Controls
            self.text_rnd.draw_text("WASD = Move | Mouse = Aim | Left Click = Reject", self.width/2, self.height - 40, size=20, color=(100, 100, 100), center=True)

        elif self.state == "PLAYING":
            self.game.draw()
            
        elif self.state == "FREEZE":
            self.game.draw()
            # Sudden harsh color grading overlay could go here
            
        elif self.state == "GAME_OVER":
            self.game.draw()
            renderer.draw_rect(0, 0, self.width, self.height, (0.0, 0.0, 0.0, 0.75))
            self.text_rnd.draw_text("LOVE FOUND YOU", self.width/2, self.height/2 - 70, size=72, color=(255, 50, 50), center=True)
            self.text_rnd.draw_text(f"Final Rejection Count: {self.game.score}", self.width/2, self.height/2 + 20, size=32, color=(200, 230, 255), center=True)
            self.text_rnd.draw_text(f"Best Rejection Count: {self.game.highscore}", self.width/2, self.height/2 + 60, size=24, color=(150, 200, 255), center=True)
            self.text_rnd.draw_text("Press 'R' to Retry", self.width/2, self.height/2 + 130, size=24, color=(200, 255, 200), center=True)
            self.text_rnd.draw_text("Press 'ESC' for Menu", self.width/2, self.height/2 + 170, size=20, color=(150, 150, 150), center=True)
            
        elif self.state == "PAUSED":
            self.game.draw()
            renderer.draw_rect(0, 0, self.width, self.height, (0.0, 0.0, 0.0, 0.7))
            self.text_rnd.draw_text("PAUSED", self.width/2, self.height/2, size=64, color=(255, 255, 255), center=True)
            self.text_rnd.draw_text("Press ESC to Resume", self.width/2, self.height/2 + 60, size=24, color=(200, 200, 200), center=True)

def main():
    pygame.init()
    width, height = 800, 600
    pygame.display.set_mode((width, height), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("LOVE ARENA")
    
    renderer.init_opengl(width, height)
    app = App(width, height)
    clock = pygame.time.Clock()
    running = True
    
    while running:
        dt = clock.tick(60) / 1000.0
        events = pygame.event.get()
        for event in events:
            if event.type == QUIT:
                running = False
                
        app.update(dt, events)
        app.draw()
        pygame.display.flip()
        
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
