import pygame
from typing import Optional

class Renderer:
    """Handles drawing with a fixed timestep and smooth scaling.

    - Uses pygame.time.Clock to cap at target FPS.
    - Provides `smoothscale` for high‑resolution assets.
    - Simple camera offset for larger worlds.
    """
    def __init__(self, screen: pygame.Surface, target_fps: int = 60):
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.target_fps = target_fps
        self.camera_x = 0
        self.camera_y = 0
        # Store a surface for off‑screen rendering at native resolution
        self.buffer = pygame.Surface(self.screen.get_size()).convert_alpha()

    def tick(self) -> float:
        """Advance the clock and return delta time in seconds."""
        dt_ms = self.clock.tick(self.target_fps)
        return dt_ms / 1000.0

    def set_camera(self, x: int, y: int):
        self.camera_x = x
        self.camera_y = y

    def draw_surface(self, surf: pygame.Surface, pos: tuple[int, int]):
        """Blit a surface onto the buffer applying camera offset."""
        x, y = pos
        self.buffer.blit(surf, (x - self.camera_x, y - self.camera_y))

    def present(self, smooth: bool = True):
        """Copy buffer to the actual screen. If `smooth` is True, use smoothscale.

        This enables a Terraria‑style pixel‑art look at higher resolutions.
        """
        if smooth:
            # smoothscale to screen size (in case we render at a lower internal resolution)
            scaled = pygame.transform.smoothscale(self.buffer, self.screen.get_size())
            self.screen.blit(scaled, (0, 0))
        else:
            self.screen.blit(self.buffer, (0, 0))
        pygame.display.flip()
        # Clear buffer for next frame
        self.buffer.fill((0, 0, 0, 0))
