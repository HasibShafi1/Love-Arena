import math
import random
import renderer

class Particle:
    def __init__(self, x, y, vx, vy, color, lifespan, size):
        self.x, self.y = x, y
        self.vx, self.vy = vx, vy
        self.color = color
        self.lifespan = lifespan
        self.max_lifespan = max(0.01, lifespan)
        self.size = size
        self.active = True

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.lifespan -= dt
        if self.lifespan <= 0:
            self.active = False
            
    def draw(self):
        if not self.active: return
        alpha = max(0.0, self.lifespan / self.max_lifespan)
        # Safely unpack — color may be (r,g,b) or (r,g,b,a); we only need rgb
        r, g, b = self.color[0], self.color[1], self.color[2]
        renderer.draw_rect(self.x - self.size/2, self.y - self.size/2, self.size, self.size, (r, g, b, alpha))

class ParticleSystem:
    def __init__(self):
        self.particles = []

    def spawn_shatter(self, x, y, color=(1.0, 0.0, 0.0), count=15):
        """Bursting shards when hearts break. Accepts both (r,g,b) and (r,g,b,a)."""
        # Strip alpha channel if present so Particle always gets a safe (r,g,b) tuple
        safe_color = (color[0], color[1], color[2])
        for _ in range(count):
            vx, vy = random.uniform(-200, 200), random.uniform(-200, 200)
            lifespan = random.uniform(0.3, 0.7)
            size = random.uniform(3.0, 8.0)
            self.particles.append(Particle(x, y, vx, vy, safe_color, lifespan, size))

    def update(self, dt):
        for p in self.particles: p.update(dt)
        self.particles = [p for p in self.particles if p.active]

    def draw(self):
        for p in self.particles: p.draw()

class AmbientSymbol:
    """Drifting tiny hearts/circles in the deep background"""
    def __init__(self, x, y, speed, scale):
        self.x, self.y = x, y
        self.speed = speed
        self.scale = scale
        self.offset = random.uniform(0, 10)
        self.timer = 0

    def update(self, dt, height, width):
        self.y -= self.speed * dt # Float upwards romantically
        self.timer += dt
        if self.y < -50:
            self.y = height + 50
            self.x = random.uniform(0, width)

    def draw(self):
        # Slightly swaying x
        drift_x = self.x + math.sin(self.timer * 2 + self.offset) * 20
        # Draw tiny ambient hearts faintly
        renderer.draw_heart(drift_x, self.y, self.scale, (1.0, 0.2, 0.3, 0.2), split=False)

class AmbientWorld:
    def __init__(self, width, height, num_symbols=40):
        self.width = width
        self.height = height
        self.symbols = []
        for _ in range(num_symbols):
            x = random.uniform(0, width)
            y = random.uniform(0, height)
            speed = random.uniform(10, 40)
            scale = random.uniform(0.5, 1.2)
            self.symbols.append(AmbientSymbol(x, y, speed, scale))

    def update(self, dt):
        for sym in self.symbols:
            sym.update(dt, self.height, self.width)

    def draw(self):
        renderer.draw_arena_floor(self.width, self.height)
        for sym in self.symbols:
            sym.draw()
