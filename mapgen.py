import numpy as np
import pygame

FOND = (40, 40, 40)


class Map:
    """Carte de w x h cases, chaque case faisant tile_size pixels."""

    def __init__(self, w, h, tile_size):
        self.w, self.h = w, h
        self.tile_size = tile_size
        self.grille = np.zeros((h, w), dtype=np.uint8)  # 0 = libre, 1 = occupé
        self.image = self.vers_surface()

    def vers_surface(self):
        rgb = np.full((self.w, self.h, 3), FOND, dtype=np.uint8)
        surf = pygame.surfarray.make_surface(rgb)
        return pygame.transform.scale(
            surf, (self.w * self.tile_size, self.h * self.tile_size)
        )

    def est_libre(self, x, y, w, h, marge=1):
        """True si le rectangle (+ marge) ne touche aucune case occupée."""
        x0, y0 = max(0, x - marge), max(0, y - marge)
        x1, y1 = x + w + marge, y + h + marge
        return not self.grille[y0:y1, x0:x1].any()

    def occuper(self, x, y, w, h):
        self.grille[y:y + h, x:x + w] = 1
