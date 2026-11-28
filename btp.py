import random

COULEURS = {
    "maison": (110, 210, 10),
    "CC": (200, 100, 100),
}


class Batiment:
    def __init__(self, type, x, y, w, h):
        self.type = type
        self.x, self.y = x, y
        self.w, self.h = w, h

    def __str__(self):
        return f"{self.type} ({self.x}, {self.y}) {self.w}x{self.h}"

    @property
    def couleur(self):
        return COULEURS.get(self.type, (255, 255, 255))

    def rect_px(self, tile_size):
        return (
            self.x * tile_size,
            self.y * tile_size,
            self.w * tile_size,
            self.h * tile_size,
        )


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
