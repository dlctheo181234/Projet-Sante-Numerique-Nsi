import random

import pygame

# Les listes qui vont contenir les images :
SPR_BATM_LIST = ["Assets/Maison_0.png", "Assets/Maison_1.png", "Assets/Maison_2.png"]
SPR_BATC_LIST = ["Assets/CC_0.png", "Assets/CC_1.png", "Assets/CC_2.png", "Assets/CC_3.png"]


class Batiment:
    def __init__(self, type, x, y, w, h):
        self.type = type
        self.x, self.y = x, y
        self.w, self.h = w, h
        self.count = 0
        self.workers = []

        match self.type:
            case "maison":
                self.sprite = self.sprite_generer(SPR_BATM_LIST[random.randint(0, len(SPR_BATM_LIST) - 1)], 50, 50)
            case "CC":
                self.sprite = self.sprite_generer(SPR_BATC_LIST[random.randint(0, len(SPR_BATC_LIST) - 1)], 100, 100)
            case _:
                self.sprite = None  # Au cas où.

    def __str__(self):
        return f"{self.type} ({self.x}, {self.y}) {self.w}x{self.h}"

    def rect_px(self, tile_size):
        return (
            self.x * tile_size,
            self.y * tile_size,
            self.w * tile_size,
            self.h * tile_size,
        )

    def sprite_generer(self, image, w_scale, h_scale):  # Pour s'occuper du sprite.
        image_r = pygame.image.load(image).convert_alpha()
        image_r = pygame.transform.scale(image_r, (w_scale, h_scale))
        return image_r


def generer_batiments(carte, nb, type_bat, w, h, marge=1, essais=200):
    """Place nb bâtiments aléatoirement, sans qu'ils se touchent (marge en cases)."""
    batiments = []
    for _ in range(nb):
        for _ in range(essais):
            x = random.randint(0, carte.w - w)
            y = random.randint(0, carte.h - h)
            if carte.est_libre(x, y, w, h, marge):
                carte.occuper(x, y, w, h)
                batiments.append(Batiment(type_bat, x, y, w, h))
                break
        else:
            print(f"Pas de place pour un(e) {type_bat}")
    return batiments
