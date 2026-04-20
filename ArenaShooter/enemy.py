import math
import renderer
import utils

class HeartEnemy:
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.speed = 100.0
        self.target_scale = 1.0 # 1.0 roughly equals ~20px width mathematically
        self.current_scale = 0.0
        self.max_health = 1
        self.health = 1
        self.active = True
        self.broken = False
        self.color = (1.0, 0.0, 0.0, 1.0) # Standard Red
        
        self.pulse_timer = 0.0 # Time tracking for heartbeat pulsing
        
    @property
    def hit_radius(self):
        return self.current_scale * 16.0 # Magic number tied to the parametric equation X bounds

    def take_damage(self, amount):
        self.health -= amount
        if self.health <= 0:
            self.active = False
            
    def update(self, dt, player_x, player_y, speed_mult=1.0):
        # Spawn scale animation
        if self.current_scale < self.target_scale:
            self.current_scale = min(self.target_scale, self.current_scale + dt * 3.0)
            
        self.pulse_timer += dt
        
        # Chase logic — speed boosted by score-based multiplier
        angle = utils.calculate_angle(self.x, self.y, player_x, player_y)
        self.x += math.cos(angle) * self.speed * speed_mult * dt
        self.y += math.sin(angle) * self.speed * speed_mult * dt
        
    def draw(self):
        # Math heartbeat: scales up and down slightly via sin wave
        pulse = 1.0 + math.sin(self.pulse_timer * 8.0) * 0.1
        renderer.draw_heart(self.x, self.y, self.current_scale * pulse, self.color, split=self.broken)

class FastPinkHeart(HeartEnemy):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.speed = 180.0
        self.target_scale = 0.65 # Smaller
        self.color = (1.0, 0.4, 0.7, 1.0) # Hot Pink
        self.max_health = 1
        self.health = 1

class DarkBrokenHeart(HeartEnemy):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.speed = 60.0 # Sluggish
        self.target_scale = 1.5 # Massive
        self.color = (0.3, 0.0, 0.5, 1.0) # Deep dark purple/blackish
        self.max_health = 4
        self.health = 4
        self.broken = True
