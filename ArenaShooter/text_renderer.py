import pygame
from OpenGL.GL import *

class TextRenderer:
    """
    Renders Pygame standard TrueType fonts directly onto OpenGL Textures.
    Implements a texture caching mechanism so we do not bind 60 new textures a second.
    """
    def __init__(self):
        self.font_cache = {} # Font object pool
        self.texture_cache = {} # Rendered string cache map { cache_key: (tex_id, width, height) }
    
    def get_font(self, size, font_name=None):
        key = (size, font_name)
        if key not in self.font_cache:
            # Use pygame default font if none specified
            self.font_cache[key] = pygame.font.Font(font_name, size)
        return self.font_cache[key]
        
    def _create_text_texture(self, text, font, color):
        """Renders Pygame text to a surface, converts to raw string, loads to OpenGL Texture"""
        # Ensure we always deal with strings
        text_str = str(text)
        
        # Anti-aliased render
        text_surface = font.render(text_str, True, color)
        
        # Extract pixel data compatible with OpenGL RGBA
        text_data = pygame.image.tostring(text_surface, "RGBA", True)
        width, height = text_surface.get_width(), text_surface.get_height()
        
        # Generate and bind a new texture ID
        tex_id = glGenTextures(1)
        glBindTexture(GL_TEXTURE_2D, tex_id)
        
        # Setup texture interpolation (Nearest neighbor for crispness or Linear for smoothness)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
        
        # Upload surface data to graphics card
        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, width, height, 0, GL_RGBA, GL_UNSIGNED_BYTE, text_data)
        
        # Unbind
        glBindTexture(GL_TEXTURE_2D, 0)
        
        return tex_id, width, height

    def draw_text(self, text, x, y, size=24, color=(255, 255, 255), center=False, update_frequently=False):
        """
        Public method to draw requested text.
        If update_frequently = True (like a score counter), it shouldn't be permanently cached unless deleted.
        To avoid memory leaks, dynamic score text might be deleted immediately, or we cache all unique scores.
        Given memory limits are high today, caching scores up to 100,000 uniquely is fine, but we'll manage it cleanly.
        """
        cache_key = (str(text), size, color)
        
        if cache_key not in self.texture_cache:
            font = self.get_font(size)
            tex_id, w, h = self._create_text_texture(text, font, color)
            self.texture_cache[cache_key] = (tex_id, w, h)
            
        tex_id, w, h = self.texture_cache[cache_key]
        
        # Adjust position if center alignment requested
        target_x = x - (w / 2.0) if center else x
        target_y = y - (h / 2.0) if center else y
        
        # Reset transformations so text isn't affected by previously drawn objects (like moving stars)
        glLoadIdentity()
        
        # Render the Quad mapped with the texture
        glEnable(GL_TEXTURE_2D)
        glBindTexture(GL_TEXTURE_2D, tex_id)
        
        glColor3f(1.0, 1.0, 1.0) # White, because color is heavily baked into the texture RGBA
        glBegin(GL_QUADS)
        
        # Note: In Pygame tostring(..., True), the image is flipped, so Y=0 is bottom
        # Because we setup Ortho2D so Y=0 is TOP, we must map texture coordinates correctly.
        glTexCoord2f(0, 0); glVertex2f(target_x, target_y + h)
        glTexCoord2f(1, 0); glVertex2f(target_x + w, target_y + h)
        glTexCoord2f(1, 1); glVertex2f(target_x + w, target_y)
        glTexCoord2f(0, 1); glVertex2f(target_x, target_y)
        
        glEnd()
        
        glBindTexture(GL_TEXTURE_2D, 0)
        glDisable(GL_TEXTURE_2D)
