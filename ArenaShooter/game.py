import random
import os
import pygame
import renderer
import utils
from player import Player
from enemy import HeartEnemy, FastPinkHeart, DarkBrokenHeart
from particles import ParticleSystem, AmbientWorld

class Game:
    def __init__(self, width, height, audio_mgr, text_rnd):
        self.screen_width = width
        self.screen_height = height
        self.audio = audio_mgr
        self.text_rnd = text_rnd
        
        # VFX
        self.ambient = AmbientWorld(width, height, num_symbols=30)
        self.particles = ParticleSystem()
        self.shake_timer = 0.0
        self.shake_intensity = 0.0
        self.shake_x, self.shake_y = 0, 0
        
        self.highscore = self.load_highscore()
        self.reset()
        
    def load_highscore(self):
        try:
            with open("highscore.txt", "r") as f:
                return int(f.read().strip())
        except:
            return 0
            
    def save_highscore(self):
        if self.score > self.highscore:
            self.highscore = self.score
            try:
                with open("highscore.txt", "w") as f:
                    f.write(str(self.highscore))
            except:
                pass

    def reset(self):
        self.player = Player(self.screen_width / 2, self.screen_height / 2)
        self.bullets = []
        self.enemies = []
        self.particles.particles.clear()
        
        self.score = 0
        self.game_over = False
        
        self.spawn_timer = 0.0
        self.spawn_interval = 2.0
        self.difficulty_timer = 0.0
        
    def add_screen_shake(self, intensity, duration):
        self.shake_intensity = intensity
        self.shake_timer = duration

    def spawn_enemy(self):
        side = random.randint(0, 3)
        margin = 40
        ex, ey = 0, 0
        if side == 0:
            ex = random.uniform(0, self.screen_width)
            ey = -margin
        elif side == 1:
            ex = self.screen_width + margin
            ey = random.uniform(0, self.screen_height)
        elif side == 2:
            ex = random.uniform(0, self.screen_width)
            ey = self.screen_height + margin
        elif side == 3:
            ex = -margin
            ey = random.uniform(0, self.screen_height)

        rand_val = random.random()
        # Difficulty creeping introduces harder hearts faster
        if rand_val < 0.10 + min(0.2, self.difficulty_timer / 100.0):
            self.enemies.append(DarkBrokenHeart(ex, ey))
        elif rand_val < 0.30 + min(0.2, self.difficulty_timer / 100.0):
            self.enemies.append(FastPinkHeart(ex, ey))
        else:
            self.enemies.append(HeartEnemy(ex, ey))

    def update(self, dt):
        if self.game_over:
            return
            
        # Background stars
        self.ambient.update(dt)
        self.particles.update(dt)
        
        # Screen Shake Update
        if self.shake_timer > 0:
            self.shake_timer -= dt
            self.shake_x = random.uniform(-self.shake_intensity, self.shake_intensity)
            self.shake_y = random.uniform(-self.shake_intensity, self.shake_intensity)
            self.shake_intensity *= 0.9
        else:
            self.shake_x, self.shake_y = 0, 0

        # Player
        self.player.update(dt, self.screen_width, self.screen_height)
        
        # Shoot
        if pygame.mouse.get_pressed()[0]:
            new_bullet = self.player.shoot()
            if new_bullet:
                self.audio.play("shoot")
                self.bullets.append(new_bullet)
                
        # Bullets
        for bullet in self.bullets:
            bullet.update(dt)
        self.bullets = [b for b in self.bullets if b.active]
        
        # Spawning & Difficulty
        self.difficulty_timer += dt
        self.spawn_interval = max(0.4, 2.0 - (self.difficulty_timer / 15.0) * 0.3)
        self.spawn_timer -= dt
        if self.spawn_timer <= 0:
            self.spawn_enemy()
            self.spawn_timer = self.spawn_interval
            
        # Collisions
        # Score-based speed multiplier: every 5 rejections enemies get 5% faster, capped at 3x
        speed_mult = min(3.0, 1.0 + (self.score // 5) * 0.05)

        for enemy in self.enemies:
            enemy.update(dt, self.player.x, self.player.y, speed_mult)
            
            # Enemy hits Player
            if utils.distance(enemy.x, enemy.y, self.player.x, self.player.y) < (enemy.hit_radius + self.player.size):
                self.player.take_damage(20)
                enemy.active = False
                self.audio.play("nope")
                self.add_screen_shake(15.0, 0.4)
                self.particles.spawn_shatter(self.player.x, self.player.y, color=(1.0, 0.0, 0.0), count=5)
                
                if not self.player.active:
                    self.audio.play("nope")
                    self.save_highscore()
                    self.game_over = True
                    return
                    
            # Bullet hits Enemy
            for bullet in self.bullets:
                if utils.distance(enemy.x, enemy.y, bullet.x, bullet.y) < (enemy.hit_radius + bullet.radius):
                    enemy.take_damage(1)
                    bullet.active = False
                    
                    if not enemy.active:
                        self.audio.play("nope")
                        self.score += 1
                        if self.score > self.highscore:
                            self.highscore = self.score
                        self.particles.spawn_shatter(enemy.x, enemy.y, color=enemy.color, count=15)
                    else:
                        # NOPE sound when bullet chips an enemy
                        self.audio.play("nope")
                        self.particles.spawn_shatter(enemy.x, enemy.y, color=enemy.color, count=3)
                        
        self.enemies = [e for e in self.enemies if e.active]

    def draw_ui(self):
        # Health Bar
        hp_ratio = max(0.0, self.player.health / self.player.max_health)
        renderer.draw_rect(20, 20, 200, 15, (0.2, 0.0, 0.0, 0.8)) # Deep Red
        renderer.draw_rect(20, 20, 200 * hp_ratio, 15, (0.0, 0.8, 0.4, 0.9)) # Neon Green
        
        self.text_rnd.draw_text(f"Rejected: {self.score}", 20, 50, size=24, color=(255, 255, 255))
        self.text_rnd.draw_text(f"Best Rejection: {self.highscore}", 20, 80, size=18, color=(150, 255, 150))
        # Show current difficulty multiplier
        speed_mult = min(3.0, 1.0 + (self.score // 5) * 0.05)
        self.text_rnd.draw_text(f"Rage Level: x{speed_mult:.2f}", 20, 104, size=16, color=(255, 100, 100))
        
    def draw(self):
        self.ambient.draw()
        
        from OpenGL.GL import glPushMatrix, glPopMatrix, glTranslatef
        glPushMatrix()
        glTranslatef(self.shake_x, self.shake_y, 0)
        
        self.particles.draw()
        self.player.draw()
        
        for bullet in self.bullets:
            bullet.draw()
            
        for enemy in self.enemies:
            enemy.draw()
            
        glPopMatrix()
        
        self.draw_ui()
