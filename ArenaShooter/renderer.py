import math
from OpenGL.GL import *
from OpenGL.GLU import *

def init_opengl(width, height):
    glClearColor(0.02, 0.0, 0.05, 1.0) # Dark base
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    glViewport(0, 0, width, height)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, width, height, 0)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

def clear_screen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

def _unpack_color(color):
    if len(color) == 3:
        return color[0], color[1], color[2], 1.0
    return color[0], color[1], color[2], color[3]

def draw_rect(x, y, width, height, color):
    r, g, b, a = _unpack_color(color)
    glLoadIdentity()
    glTranslatef(x, y, 0)
    glColor4f(r, g, b, a)
    glBegin(GL_QUADS)
    glVertex2f(0, 0)
    glVertex2f(width, 0)
    glVertex2f(width, height)
    glVertex2f(0, height)
    glEnd()

def draw_circle(x, y, radius, color, segments=16):
    r, g, b, a = _unpack_color(color)
    glLoadIdentity()
    glTranslatef(x, y, 0)
    glColor4f(r, g, b, a)
    glBegin(GL_POLYGON)
    for i in range(segments):
        theta = 2.0 * math.pi * float(i) / float(segments)
        glVertex2f(radius * math.cos(theta), radius * math.sin(theta))
    glEnd()

def draw_arena_floor(width, height):
    """Draws a deep crimson mapping into dark vignette"""
    glLoadIdentity()
    glBegin(GL_QUADS)
    # Bright center crimson
    glColor4f(0.1, 0.0, 0.02, 1.0)
    glVertex2f(0, 0)
    glVertex2f(width, 0)
    # Pitch black bottom
    glColor4f(0.0, 0.0, 0.0, 1.0)
    glVertex2f(width, height)
    glVertex2f(0, height)
    glEnd()

# === LOVE ARENA SHAPES ===

def get_heart_vertex(t, scale):
    """Parametric trigonometric equation mapping a geometric heart"""
    # x = 16 * sin^3(t)
    hx = 16 * (math.sin(t) ** 3)
    # y = 13*cos(t) - 5*cos(2t) - 2*cos(3t) - cos(4t)
    hy = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
    # OpenGL Pyframe maps Y downwards, so we flip hy
    return hx * scale, -hy * scale

def draw_heart(x, y, scale, color, split=False):
    """Draws a math-generated pulsing heart, with optional broken visual split"""
    r, g, b, a = _unpack_color(color)
    glLoadIdentity()
    glTranslatef(x, y, 0)
    
    # Render half polygons separated slightly if broken
    if split:
        glColor4f(r, g, b, a)
        # Left half
        glBegin(GL_POLYGON)
        for i in range(16):
            t = math.pi + (math.pi * i / 15) # PI to 2PI (Left side parametric sweep)
            hx, hy = get_heart_vertex(t, scale)
            glVertex2f(hx - scale*2, hy)
        glEnd()
        # Right half
        glBegin(GL_POLYGON)
        for i in range(16):
            t = 0 + (math.pi * i / 15) # 0 to PI
            hx, hy = get_heart_vertex(t, scale)
            glVertex2f(hx + scale*2, hy)
        glEnd()
        
        # Draw a jagged crack through the middle
        glColor4f(0.0, 0.0, 0.0, 1.0)
        glBegin(GL_LINE_STRIP)
        glVertex2f(0, -scale*10)
        glVertex2f(-scale*2, 0)
        glVertex2f(scale*2, scale*5)
        glVertex2f(0, scale*15)
        glEnd()
    else:
        # Full solid polygon
        glColor4f(r, g, b, a)
        glBegin(GL_POLYGON)
        for i in range(32):
            t = 2.0 * math.pi * float(i) / 32.0
            hx, hy = get_heart_vertex(t, scale)
            glVertex2f(hx, hy)
        glEnd()

def draw_boy(x, y, size, angle, hit_flash=False):
    """Draw a geometrically pieced boy character pivoting an arm toward the mouse"""
    glLoadIdentity()
    glTranslatef(x, y, 0)
    
    c_body = (0.2, 0.2, 0.3, 1.0)
    c_head = (0.8, 0.7, 0.6, 1.0) # Pale skin tone
    if hit_flash:
        c_body = (1.0, 0.0, 0.0, 1.0) 
        c_head = (1.0, 0.0, 0.0, 1.0)
        
    # Torso (Dark Blue)
    glColor4f(*c_body)
    glBegin(GL_QUADS)
    glVertex2f(-size*0.4, -size*0.1)
    glVertex2f(size*0.4, -size*0.1)
    glVertex2f(size*0.4, size*1.2)
    glVertex2f(-size*0.4, size*1.2)
    glEnd()
    
    # Head Base (Pale Skin Circle)
    glColor4f(*c_head)
    glBegin(GL_POLYGON)
    for i in range(16):
        theta = 2.0 * math.pi * float(i) / 16.0
        glVertex2f((size*0.6) * math.cos(theta), -size*0.5 + (size*0.6) * math.sin(theta))
    glEnd()
    
    # Pointer Cannon Arm (Pivoting dynamically based on Angle!)
    glLoadIdentity()
    glTranslatef(x, y, 0)
    # The shoulder pivots exactly focusing on the mouse Cartesian mapping
    glRotatef(math.degrees(angle), 0, 0, 1) 
    
    glColor4f(0.6, 0.8, 1.0, 1.0) # Cyan Launcher
    glBegin(GL_QUADS)
    glVertex2f(0, -size*0.2)
    glVertex2f(size*1.5, -size*0.1)
    glVertex2f(size*1.5, size*0.1)
    glVertex2f(0, size*0.2)
    glEnd()

def draw_ice_shard(x, y, radius, angle):
    """Draws a sharply glowing Diamond shard facing its trajectory."""
    glLoadIdentity()
    glTranslatef(x, y, 0)
    glRotatef(math.degrees(angle), 0, 0, 1)
    
    # Outer Cyan Glow
    glColor4f(0.0, 0.8, 1.0, 0.3)
    glBegin(GL_QUADS)
    glVertex2f(radius*3, 0)
    glVertex2f(0, radius*1.5)
    glVertex2f(-radius*3, 0)
    glVertex2f(0, -radius*1.5)
    glEnd()
    
    # Solid White Inner Crystal
    glColor4f(1.0, 1.0, 1.0, 1.0)
    glBegin(GL_QUADS)
    glVertex2f(radius*2, 0)
    glVertex2f(0, radius*0.5)
    glVertex2f(-radius*2, 0)
    glVertex2f(0, -radius*0.5)
    glEnd()
