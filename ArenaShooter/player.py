import math
import pygame
import renderer
import utils
from bullet import IceShard

class Player:
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.speed = 250.0
        self.size = 20
        self.angle = 0.0
        
        self.max_health = 100
        self.health = 100
        self.active = True
        
        self.shoot_cooldown = 0.15 # Fast ice shard spam
        self.current_cooldown = 0.0
        self.hit_flash_timer = 0.0
        self.is_moving = False
        
    def take_damage(self, amount):
        self.health -= amount
        self.hit_flash_timer = 0.15 # Quick red pulse
        if self.health <= 0:
            self.health = 0
            self.active = False
            
    def update(self, dt, screen_width, screen_height):
        # Cooldowns
        if self.current_cooldown > 0:
            self.current_cooldown -= dt
            
        if self.hit_flash_timer > 0:
            self.hit_flash_timer -= dt

        # Movement WASD
        keys = pygame.key.get_pressed()
        dx, dy = 0.0, 0.0
        if keys[pygame.K_w]: dy -= 1.0
        if keys[pygame.K_s]: dy += 1.0
        if keys[pygame.K_a]: dx -= 1.0
        if keys[pygame.K_d]: dx += 1.0
        
        self.is_moving = (dx != 0 or dy != 0)
        
        if self.is_moving:
            dist = math.hypot(dx, dy)
            dx /= dist
            dy /= dist
            self.x += dx * self.speed * dt
            self.y += dy * self.speed * dt
            
        # Bounds check
        self.x = max(self.size, min(self.x, screen_width - self.size))
        self.y = max(self.size, min(self.y, screen_height - self.size))
        
        # Mouse Aim
        mouse_x, mouse_y = pygame.mouse.get_pos()
        self.angle = utils.calculate_angle(self.x, self.y, mouse_x, mouse_y)
        
    def shoot(self):
        if self.current_cooldown <= 0 and self.active:
            self.current_cooldown = self.shoot_cooldown
            # Spawn shard from the tip of the pointer arm
            return IceShard(self.x + math.cos(self.angle)*(self.size*1.5), self.y + math.sin(self.angle)*(self.size*1.5), self.angle)
        return None

    def draw(self):
        renderer.draw_boy(self.x, self.y, self.size, self.angle, self.hit_flash_timer > 0)
