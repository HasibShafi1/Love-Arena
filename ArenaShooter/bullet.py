import math
import renderer

class IceShard:
    """A piercing shard of glacial rejection freezing the ambient hearts."""
    def __init__(self, x, y, angle):
        self.x, self.y = x, y
        self.angle = angle
        self.speed = 900.0 
        self.radius = 6
        self.active = True
        self.lifespan = 1.5

    def update(self, dt):
        self.x += math.cos(self.angle) * self.speed * dt
        self.y += math.sin(self.angle) * self.speed * dt
        self.lifespan -= dt
        if self.lifespan <= 0:
            self.active = False
            
    def draw(self):
        renderer.draw_ice_shard(self.x, self.y, self.radius, self.angle)
